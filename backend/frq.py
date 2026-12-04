"""Free-response practice (AP-style FRQs).

Each chapter can have a few FRQs; each FRQ has lettered parts worth one point each. Students type an
answer per part, or for graph parts (kind 'graph') answer on the graph builder, which scores them by rules
in the browser (scored_by 'auto'); only typed parts go to the AI grader. Logged-in students can have it scored by AI (frq_grader.py, up to DAILY_LIMIT FRQs a
day while the site is under its monthly budget); otherwise they score themselves against each part's
rubric line. Logged-in students' scores are saved per part (scored_by 'ai' or 'self') and count toward
topic mastery like quiz answers (see mastery.py).
"""
import os
from datetime import datetime

from flask import current_app, request
from flask_jwt_extended import get_jwt_identity, jwt_required
from flask_restx import Namespace, Resource

from exts import db
from mastery import add_mastery
import frq_grader
from models import Chapter, Frq, FrqGradeUsage, FrqPartAttempt, QuestionTopic, User, UserTopicProgress
from quiz import rewatch_at
from rate_limits import limiter

frq_ns = Namespace('frq', description="Free-response practice questions")

MAX_ANSWER_CHARS = 3000


def frq_json(frq):
    return {
        'id': frq.id,
        'title': frq.title,
        'stem': frq.stem,
        'figure': frq.figure,
        'graph': frq.graph,
        'parts': [{
            'id': p.id,
            'label': p.label,
            'kind': p.kind,
            'check': p.check,
            'prompt': p.prompt,
            'rubric': p.rubric,
            'sample_full': p.sample_full,
            'sample_miss': p.sample_miss,
            'topic_id': p.topic_id,
            'rewatch': rewatch_at(frq.chapter, p.video_start),
        } for p in frq.parts],
    }


@frq_ns.route('/chapter/<string:slug>')
class ChapterFrqs(Resource):
    def get(self, slug):
        """A chapter's FRQs, in order. Open to everyone (self-scoring needs no account)."""
        chapter = Chapter.query.filter_by(slug=slug).first()
        if not chapter:
            return {'message': 'Chapter not found'}, 404
        frqs = Frq.query.filter_by(chapter_id=chapter.id).order_by(Frq.order).all()
        return {
            'chapter': {'id': chapter.id, 'name': chapter.name, 'slug': chapter.slug},
            'frqs': [frq_json(f) for f in frqs],
        }


def save_attempts(user, scored, scored_by):
    """Save scored parts and update topic progress. scored: [(part, answer, earned, feedback)].
    Graph parts are always saved as scored_by 'auto' (the graph builder's rules scored them).
    Returns (topic_progress with mastery, topics) for the app's progress screens."""
    now = datetime.now()
    counts = {}  # topic_id -> [asked, earned]
    for part, answer, earned, feedback in scored:
        db.session.add(FrqPartAttempt(user_id=user.id, part_id=part.id, answer_text=answer[:MAX_ANSWER_CHARS],
                                      earned=earned, scored_by='auto' if part.kind == 'graph' else scored_by,
                                      feedback=feedback, answered_at=now))
        c = counts.setdefault(part.topic_id, [0, 0])
        c[0] += 1
        c[1] += earned

    # Keep the all-time counts in step so the topic shows up on progress screens
    topic_progress, topics = {}, {}
    for topic_id, (asked, earned) in counts.items():
        tp = UserTopicProgress.query.filter_by(user_id=user.id, topic_id=topic_id).first()
        if tp:
            tp.questions_asked += asked
            tp.answered_correctly += earned
        else:
            tp = UserTopicProgress(user_id=user.id, topic_id=topic_id,
                                   questions_asked=asked, answered_correctly=earned)
            db.session.add(tp)
            db.session.flush()
        topic = db.session.get(QuestionTopic, topic_id)
        topic_progress[topic_id] = {
            'percent_correct': int(tp.answered_correctly / tp.questions_asked * 100),
            'questions_asked': tp.questions_asked,
            'answered_correctly': tp.answered_correctly,
            'topic_progress_id': tp.id,
        }
        topics[topic_id] = {'chapter_id': topic.chapter_id, 'topic_name': topic.name}
    db.session.commit()
    return add_mastery(topic_progress, user.id), topics


def _graph_feedback(part, item):
    if part.kind != 'graph':
        return None
    return str(item.get('feedback') or '')[:1000] or None


def _user_and_frq(data):
    user = User.query.filter_by(username=get_jwt_identity()).first()
    frq_id = data.get('frq_id')
    frq = db.session.get(Frq, int(frq_id)) if str(frq_id or '').isdigit() else None
    return user, frq


@frq_ns.route('/attempts')
class FrqAttempts(Resource):
    @jwt_required()
    def post(self):
        """Save a logged-in student's self-scored FRQ: {frq_id, parts: [{part_id, answer, earned, feedback?}]}.
        Graph parts arrive already scored by the graph builder, with its feedback."""
        data = request.get_json(silent=True) or {}
        user, frq = _user_and_frq(data)
        if not user:
            return {'message': 'User not found'}, 404
        if not frq:
            return {'message': 'FRQ not found'}, 404
        parts = {p.id: p for p in frq.parts}
        scored = [(parts[item['part_id']], str(item.get('answer') or ''), item['earned'],
                   _graph_feedback(parts[item['part_id']], item))
                  for item in data.get('parts') or []
                  if item.get('part_id') in parts and isinstance(item.get('earned'), bool)]
        if not scored:
            return {'message': 'No scored parts'}, 400
        topic_progress, topics = save_attempts(user, scored, 'self')
        return {'topic_progress': topic_progress, 'topics': topics}


# ---------- AI grading ----------

DAILY_LIMIT = int(os.getenv('FRQ_DAILY_LIMIT', '10'))                    # graded FRQs per student per day
MONTHLY_BUDGET_USD = float(os.getenv('FRQ_MONTHLY_BUDGET_USD', '10'))   # whole site, per calendar month


def _quota(user):
    """What AI grading this student can use right now."""
    now = datetime.now()
    day_start = now.replace(hour=0, minute=0, second=0, microsecond=0)
    used_today = FrqGradeUsage.query.filter(FrqGradeUsage.user_id == user.id,
                                            FrqGradeUsage.created_at >= day_start).count()
    month_spend = db.session.query(db.func.coalesce(db.func.sum(FrqGradeUsage.cost_usd), 0.0)).filter(
        FrqGradeUsage.created_at >= day_start.replace(day=1)).scalar()
    if not os.getenv('ANTHROPIC_API_KEY'):
        reason = 'off'
    elif month_spend >= MONTHLY_BUDGET_USD:
        reason = 'site_limit'
    elif used_today >= DAILY_LIMIT:
        reason = 'daily_limit'
    else:
        reason = None
    return {'available': reason is None, 'reason': reason, 'daily_limit': DAILY_LIMIT,
            'remaining_today': max(0, DAILY_LIMIT - used_today)}


@frq_ns.route('/quota')
class FrqQuota(Resource):
    @jwt_required()
    def get(self):
        user = User.query.filter_by(username=get_jwt_identity()).first()
        if not user:
            return {'message': 'User not found'}, 404
        return _quota(user)


@frq_ns.route('/grade')
class FrqGrade(Resource):
    decorators = [limiter.limit("20 per minute", error_message="Too many requests. Please wait a minute.")]

    @jwt_required()
    def post(self):
        """AI-grade a logged-in student's FRQ: {frq_id, answers: {part_id: text}}, plus for graph FRQs
        graph_results: {part_id: {earned, feedback}} (scored by the graph builder) and graph_summary (a text
        description of the student's graph, so typed parts can earn consistency points). Only typed parts go
        to the AI. Uses one of the student's daily grades. On any grading problem, returns 503 with fallback=True
        so the page can switch to self-scoring (nothing is charged to the student's limit)."""
        data = request.get_json(silent=True) or {}
        user, frq = _user_and_frq(data)
        if not user:
            return {'message': 'User not found'}, 404
        if not frq:
            return {'message': 'FRQ not found'}, 404
        quota = _quota(user)
        if not quota['available']:
            return {'message': 'AI scoring is not available right now.', 'quota': quota, 'fallback': True}, 429

        raw = data.get('answers') or {}
        answers = {p.label: str(raw.get(str(p.id)) or '')[:MAX_ANSWER_CHARS] for p in frq.parts}
        text_parts = [p for p in frq.parts if p.kind != 'graph']
        graph_parts = [p for p in frq.parts if p.kind == 'graph']
        graph_raw = data.get('graph_results') or {}
        graph_results = {}
        for p in graph_parts:
            r = graph_raw.get(str(p.id))
            if not isinstance(r, dict) or not isinstance(r.get('earned'), bool):
                return {'message': 'Missing graph scores.'}, 400
            graph_results[p.label] = {'earned': r['earned'], 'feedback': str(r.get('feedback') or '')[:1000]}
        graph_summary = str(data.get('graph_summary') or '')[:MAX_ANSWER_CHARS]
        typed = [p for p in text_parts if answers[p.label].strip()]
        if not typed and not graph_parts:
            return {'message': 'Answer at least one part first.'}, 400

        results = {}
        if typed:
            model = frq_grader.DEFAULT_MODEL
            try:
                results, usage = frq_grader.grade_frq(frq, answers, grade_labels=[p.label for p in text_parts],
                                                      model=model, graph_summary=graph_summary)
            except Exception:
                current_app.logger.exception('FRQ grading failed')
                return {'message': "We couldn't score this right now. You can score it yourself instead.",
                        'fallback': True}, 503
            db.session.add(FrqGradeUsage(user_id=user.id, frq_id=frq.id, model=model,
                                         cost_usd=frq_grader.cost_usd(model, usage), created_at=datetime.now()))
        for p in text_parts:   # typed parts left blank: not earned, no AI call needed
            results.setdefault(p.label, {'earned': False, 'feedback': 'No answer was given for this part.'})
        results.update(graph_results)
        scored = [(p, answers[p.label] if p.kind != 'graph' else graph_summary,
                   bool(results[p.label]['earned']), results[p.label]['feedback'])
                  for p in frq.parts]
        topic_progress, topics = save_attempts(user, scored, 'ai')
        return {
            'parts': {str(p.id): {'earned': earned, 'feedback': fb} for p, _, earned, fb in scored},
            'topic_progress': topic_progress,
            'topics': topics,
            'quota': _quota(user),
        }
