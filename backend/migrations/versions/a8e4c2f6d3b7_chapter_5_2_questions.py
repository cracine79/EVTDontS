"""Chapter 5.2: sixteen new questions, three subtopics, one cut, two answer fixes, three new graphs

Reviewed and approved in the "Chapter 5.2 Question Review" doc (2026-11-30):
  * "Negative Externalities of Consumption" -> "MPB, MSB and Demerit Goods" (keeps the MSB < MPB, secondhand
    smoke and demerit goods questions); new topics "Overconsumption and Deadweight Loss" (MSB = MSC,
    overconsumed, deadweight loss area, overallocated by 3 million) and "Education, Legislation and Taxes"
    (per-unit tax, education campaign), with their progress.
  * Cut: the banning / black markets question (the video never covers bans), with its answers and progress.
  * Fix: the deadweight loss question's correct answer is the area between MSC and MSB (the triangle), not MPB and
    MSB; the old text becomes a distractor in place of "from zero to the socially optimal quantity".
  * Fix: "An indirect (excise) tax on the good" -> "A per-unit (specific) tax on the good".
  * New: five on MPB, MSB and demerit goods, five on overconsumption and deadweight loss, six on education,
    legislation and taxes.
  * Three new figures: Graph 1 (lettered MPB / MSB / S = MSC), Graph 2 (vape market), Graph 3 (Graph 2 + S + tax),
    plus the video's cigarette table.

Matched by chapter name, topic name and question text (ids differ between local and live databases);
each step is a no-op once applied.

Revision ID: a8e4c2f6d3b7
Revises: f3a9d5b7c1e4
Create Date: 2026-11-30
"""
import json

from alembic import op
import sqlalchemy as sa

revision = 'a8e4c2f6d3b7'
down_revision = 'f3a9d5b7c1e4'
branch_labels = None
depends_on = None

CHAPTER = '5.2 Negative Externalities of Consumption'
OLD_TOPIC = 'Negative Externalities of Consumption'
TOPICS = {
    'mpb': 'MPB, MSB and Demerit Goods',
    'over': 'Overconsumption and Deadweight Loss',
    'gov': 'Education, Legislation and Taxes',
}

MOVING = [
    ('over', "Resources are allocated efficiently from society's point of view where"),
    ('over', 'In a free market for a good with a negative externality of consumption, which of the following is '
             'true?'),
    ('over', 'In a market with a negative externality of consumption, the welfare loss (deadweight loss) is the area'),
    ('over', 'In a market for a demerit good, the free market quantity is 10 million units and the socially optimal '
             'quantity is 7 million units. Which of the following is true?'),
    ('gov', 'Which government policy would move a market with a negative externality of consumption toward the '
            'socially optimal quantity?'),
    ('gov', 'A government education campaign about the dangers of vaping is intended to'),
]

CUT = 'Which of the following is a potential drawback of banning a demerit good outright?'

# (stem, old answer, new answer): reworded in place, so each keeps its A-E position
ANSWER_FIXES = [
    ('In a market with a negative externality of consumption, the welfare loss (deadweight loss) is the area',
     'between the MPB and MSB curves, from the socially optimal quantity to the free market quantity',
     'between the MSC and MSB curves, from the socially optimal quantity to the free market quantity'),
    ('In a market with a negative externality of consumption, the welfare loss (deadweight loss) is the area',
     'between the MPB and MSB curves, from zero to the socially optimal quantity',
     'between the MPB and MSB curves, from the socially optimal quantity to the free market quantity'),
    ('Which government policy would move a market with a negative externality of consumption toward the socially '
     'optimal quantity?',
     'An indirect (excise) tax on the good', 'A per-unit (specific) tax on the good'),
]


def dot(at, label, pos):
    return {'at': at, 'label': label, 'pos': pos, 'dot': True, 'color': 'black'}


VAPE_AXES = {
    'x': {'label': 'Quantity of vapes\n(thousands)', 'max': 8.6}, 'y': {'label': 'Price ($ per vape)', 'max': 13},
    'origin': '0',
    'xTicks': [[n, str(n)] for n in range(1, 9)],
    'yTicks': [[n, str(n)] for n in range(1, 13)],
}
VAPE_CURVES = [
    {'label': 'MPB = D', 'points': [[0, 12], [8, 4]], 'color': 'demand'},
    {'label': 'MSB', 'points': [[0, 8], [7, 1]], 'color': 'purple'},
    {'label': 'S = MSC', 'points': [[0, 2], [8, 10]], 'color': 'supply'},
]

FIGURES = {
    'graph1': {
        'type': 'graph',
        'alt': 'Market for a good with a negative externality of consumption. Supply, which is also marginal social '
               'cost (S = MSC), slopes up. Demand, which is marginal private benefit (MPB = D), slopes down and '
               'crosses supply at point B, at quantity Q2. Marginal social benefit (MSB) lies below and parallel to '
               'MPB and crosses S = MSC at point A, at quantity Q1. Point C is on MSB at quantity Q2.',
        'x': {'label': 'Quantity', 'max': 10}, 'y': {'label': 'Price', 'max': 10}, 'origin': '0',
        'curves': [{'label': 'MPB = D', 'points': [[0, 9], [8, 1]], 'color': 'demand'},
                   {'label': 'MSB', 'points': [[0, 6], [6, 0]], 'color': 'purple', 'labelAt': [5.3, 1.3]},
                   {'label': 'S = MSC', 'points': [[0, 1], [8, 9]], 'color': 'supply'}],
        'guides': [[[2.5, 3.5], [2.5, 0]], [[4, 5], [4, 0]]],
        'xTicks': [[2.5, 'Q1'], [4, 'Q2']],
        'points': [dot([2.5, 3.5], 'A', 'nw'), dot([4, 5], 'B', 'n'), dot([4, 2], 'C', 'e')],
    },
    'graph2': {
        'type': 'graph',
        'alt': 'Market for vapes. S = MSC rises from $2 at zero to $10 at 8 thousand. MPB = D falls from $12 at zero '
               'to $4 at 8 thousand. MSB falls from $8 at zero to $1 at 7 thousand. MPB = D and S = MSC cross at $7 '
               'and 5 thousand vapes. MSB and S = MSC cross at $5 and 3 thousand vapes. At 5 thousand vapes, MSB is '
               '$3.',
        **VAPE_AXES,
        'curves': VAPE_CURVES,
        'guides': [[[0, 7], [5, 7]], [[5, 7], [5, 0]], [[0, 5], [3, 5]], [[3, 5], [3, 0]], [[0, 3], [5, 3]]],
    },
    'graph3': {
        'type': 'graph',
        'alt': 'Market for vapes after a per-unit tax. S = MSC rises from $2 at zero to $10 at 8 thousand. S + tax '
               'lies $4 above it, rising from $6 at zero. MPB = D falls from $12 at zero to $4 at 8 thousand. MSB '
               'falls from $8 at zero to $1 at 7 thousand. Before the tax, MPB = D and S = MSC cross at $7 and 5 '
               'thousand vapes. MPB = D and S + tax cross at $9 and 3 thousand vapes, where S = MSC is at $5.',
        **VAPE_AXES,
        'curves': VAPE_CURVES + [{'label': 'S + tax', 'points': [[0, 6], [6.6, 12.6]], 'color': 'supply'}],
        'guides': [[[0, 9], [3, 9]], [[3, 9], [3, 0]], [[0, 7], [5, 7]], [[5, 7], [5, 0]], [[0, 5], [3, 5]]],
    },
    'cigs': {
        'type': 'table',
        'caption': 'Market for cigarettes',
        'columns': ['Quantity of cigarettes (packs)', 'Marginal cost', 'Marginal private benefit'],
        'rows': [['1,000', '$4', '$8'], ['2,000', '$5', '$7'], ['3,000', '$6', '$6']],
    },
}

G1 = 'The graph shows the market for a good with a negative externality of consumption. '
G2 = 'The graph shows the market for vapes, which create a negative externality of consumption. '
CIGS = 'The table shows the marginal cost and marginal private benefit of cigarettes. '

# (topic, figure, text, video_start seconds, [(answer, is_correct), ...]) in A-E order
NEW_QUESTIONS = [
    ('mpb', 'cigs', CIGS + 'Each pack smoked also creates a $1 health-care cost borne by people other than the buyers '
                           'and sellers of cigarettes. What is the marginal social benefit of the 3,000th pack?', 402,
     [('$1', False), ('$4', False), ('$5', True), ('$6', False), ('$7', False)]),
    ('mpb', None, 'In the market for alcohol, the marginal private benefit of the 4,000th unit is $10 and its marginal '
                  'social benefit is $7. What is the external cost of consuming that unit?', 384,
     [('$3', True), ('$7', False), ('$10', False), ('$17', False), ('$70', False)]),
    ('mpb', None, 'Growing tobacco harms no one outside the market, but smoking cigarettes does. In the market for '
                  'cigarettes, which of the following is true?', 486,
     [('Marginal social benefit is greater than marginal private benefit.', False),
      ('Marginal social cost is greater than marginal private cost.', False),
      ('The supply curve is both the marginal private cost curve and the marginal social cost curve.', True),
      ('The demand curve is the marginal social benefit curve.', False),
      ('Marginal social benefit equals marginal private benefit.', False)]),
    ('mpb', None, 'Which of the following are examples of demerit goods?<br><br>'
                  'I. Alcohol<br>'
                  'II. Gambling<br>'
                  'III. A flu vaccine', 325,
     [('I only', False), ('II only', False), ('III only', False), ('I and II only', True), ('I, II and III', False)]),
    ('mpb', 'graph1', G1 + 'At any quantity, the vertical distance between the MPB = D curve and the MSB curve '
                           'represents', 672,
     [('producer surplus', False), ('the price consumers pay', False), ('deadweight loss', False),
      ('the marginal cost of production', False), ('the external cost per unit', True)]),

    ('over', 'cigs', CIGS + 'Growing tobacco harms no one outside the market, but each pack smoked creates a $1 '
                            'health-care cost borne by others. At the quantity the free market produces, which of '
                            'the following is true?', 546,
     [('Marginal social benefit equals marginal social cost.', False),
      ('Marginal social benefit exceeds marginal social cost by $1.', False),
      ('Marginal social cost exceeds marginal social benefit by $1.', True),
      ('Marginal social cost exceeds marginal social benefit by $6.', False),
      ('Marginal private benefit exceeds marginal cost by $1.', False)]),
    ('over', 'graph1', G1 + 'The socially optimal quantity is', 586,
     [('Q1, where MSB equals MSC', True), ('Q2, where MPB equals MSC', False), ('Q1, where MPB equals MSB', False),
      ('Q2, where MSB equals MSC', False), ('zero, because the good harms society', False)]),
    ('over', 'graph1', G1 + 'The deadweight loss in the free market is the area', 777,
     [('between MPB = D and MSB, from Q1 to Q2', False), ('below MSB, from 0 to Q1', False),
      ('of triangle ABC', True), ('between MPB = D and S = MSC, from 0 to Q2', False), ('A, C, Q2, Q1', False)]),
    ('over', 'graph2', G2 + 'At the quantity the free market produces, what are marginal social cost and marginal '
                            'social benefit, respectively?', 533,
     [('$7 and $3', True), ('$3 and $7', False), ('$7 and $7', False), ('$5 and $5', False), ('$7 and $5', False)]),
    ('over', None, 'In a market with a negative externality of consumption, the free market produces more than the '
                   'socially optimal quantity because', 608,
     [('producers base their decisions on marginal social cost', False),
      ('consumers base their decisions on marginal private benefit and ignore the external cost', True),
      ('the government sets the price below equilibrium', False),
      ('marginal social benefit is greater than marginal private benefit', False),
      ('consumers base their decisions on marginal social benefit', False)]),

    ('gov', None, 'Which of the following is an example of legislation to reduce the consumption of cigarettes?', 883,
     [('A television campaign showing the health risks of smoking', False),
      ('A per-unit tax on cigarette manufacturers', False),
      ('A law banning smoking in restaurants and other public spaces', True),
      ('A subsidy to tobacco farmers', False), ('A price ceiling on cigarettes', False)]),
    ('gov', 'graph2', G2 + 'Which per-unit tax on vape producers would move the market to the socially optimal '
                           'quantity?', 944,
     [('$2', False), ('$3', False), ('$4', True), ('$5', False), ('$7', False)]),
    ('gov', 'graph3', 'The graph shows the market for vapes after the government imposes a per-unit tax on producers, '
                      'shifting supply to S + tax. After the tax, what price do consumers pay and what price do '
                      'producers receive after paying the tax, respectively?', 962,
     [('$9 and $5', True), ('$7 and $7', False), ('$9 and $7', False), ('$7 and $3', False), ('$5 and $9', False)]),
    ('gov', None, 'Economists favor a per-unit tax equal to the external cost of a demerit good because the tax', 980,
     [('raises consumption to the socially optimal quantity', False), ('shifts the MSB curve to the right', False),
      ('eliminates consumer surplus', False),
      ('turns an external cost into a cost paid by buyers and sellers in the market', True),
      ('lets the government set the price of the good', False)]),
    ('gov', None, 'Which of the following government policies would reduce the consumption of cigarettes toward the '
                  'socially optimal quantity?<br><br>'
                  'I. An advertising campaign about the health risks of smoking<br>'
                  'II. Raising the minimum age to buy cigarettes<br>'
                  'III. A per-unit subsidy to cigarette producers', 821,
     [('I only', False), ('II only', False), ('I and II only', True), ('II and III only', False),
      ('I, II and III', False)]),
    ('gov', None, 'The government imposes a per-unit tax on cigarette producers equal to the external cost of smoking. '
                  'Which of the following will occur?<br><br>'
                  'I. The price consumers pay increases.<br>'
                  'II. The price producers receive after paying the tax decreases.<br>'
                  'III. The quantity of cigarettes falls to the socially optimal quantity.', 1001,
     [('I only', False), ('III only', False), ('I and II only', False), ('I and III only', False),
      ('I, II and III', True)]),
]


def upgrade():
    conn = op.get_bind()
    one = lambda sql, **kw: conn.execute(sa.text(sql), kw).scalar()
    run = lambda sql, **kw: conn.execute(sa.text(sql), kw)

    chapter_id = one("SELECT id FROM chapter WHERE name = :n", n=CHAPTER)
    if chapter_id is None:
        return

    def topic(name):
        found = one("SELECT id FROM question_topic WHERE chapter_id = :c AND name = :n", c=chapter_id, n=name)
        if found is None:
            found = one("INSERT INTO question_topic (name, chapter_id) VALUES (:n, :c) RETURNING id", n=name, c=chapter_id)
        return found

    def progress_counts(qids):
        return conn.execute(sa.text(
            "SELECT user_id, count(*), sum(CASE WHEN is_correct THEN 1 ELSE 0 END) FROM user_performance "
            "WHERE question_id = ANY(:q) GROUP BY user_id"), {'q': list(qids)}).all()

    def take_out(qids, from_topic):
        for user_id, asked, correct in progress_counts(qids):
            run("UPDATE user_topic_progress SET questions_asked = GREATEST(questions_asked - :a, 0), "
                "answered_correctly = GREATEST(LEAST(answered_correctly - :r, questions_asked - :a), 0) "
                "WHERE user_id = :u AND topic_id = :t", a=asked, r=correct, u=user_id, t=from_topic)
        run("DELETE FROM user_topic_progress WHERE topic_id = :t AND questions_asked = 0", t=from_topic)

    def move(qids, from_topic, to_topic):
        if not qids:
            return
        for user_id, asked, correct in progress_counts(qids):
            updated = run("UPDATE user_topic_progress SET questions_asked = questions_asked + :a, "
                          "answered_correctly = answered_correctly + :r WHERE user_id = :u AND topic_id = :t",
                          a=asked, r=correct, u=user_id, t=to_topic).rowcount
            if not updated:
                run("INSERT INTO user_topic_progress (user_id, topic_id, questions_asked, answered_correctly) "
                    "VALUES (:u, :t, :a, :r)", u=user_id, t=to_topic, a=asked, r=correct)
        take_out(qids, from_topic)
        run("UPDATE question SET topic_id = :t WHERE id = ANY(:q)", t=to_topic, q=list(qids))

    def ids(sql, **kw):
        return [r[0] for r in conn.execute(sa.text(sql), kw).all()]

    # Rename (progress stays with the topic id), add two topics
    run("UPDATE question_topic SET name = :new WHERE chapter_id = :c AND name = :old",
        new=TOPICS['mpb'], old=OLD_TOPIC, c=chapter_id)
    topics = {key: topic(name) for key, name in TOPICS.items()}

    # Cut the banning / black markets question with its answers and progress
    cut = ids("SELECT id FROM question WHERE chapter_id = :c AND text = :t", c=chapter_id, t=CUT)
    if cut:
        for t in set(ids("SELECT topic_id FROM question WHERE id = ANY(:q)", q=cut)):
            take_out(ids("SELECT id FROM question WHERE id = ANY(:q) AND topic_id = :t", q=cut, t=t), t)
        run("DELETE FROM user_performance WHERE question_id = ANY(:q)", q=cut)
        run("DELETE FROM answer WHERE question_id = ANY(:q)", q=cut)
        run("DELETE FROM question WHERE id = ANY(:q)", q=cut)

    # Move six questions to the new topics
    for dest, text in MOVING:
        qids = ids("SELECT id FROM question WHERE chapter_id = :c AND topic_id = :f AND text = :t",
                   c=chapter_id, f=topics['mpb'], t=text)
        move(qids, topics['mpb'], topics[dest])

    # Reword answers in place (in order: the deadweight loss answer frees its old text for the distractor).
    # Skipped once the new text is there, since the old correct text comes back as a distractor.
    for stem, old, new in ANSWER_FIXES:
        for qid in ids("SELECT id FROM question WHERE chapter_id = :c AND text = :s", c=chapter_id, s=stem):
            if one("SELECT count(*) FROM answer WHERE question_id = :q AND text = :n", q=qid, n=new):
                continue
            run("UPDATE answer SET text = :n WHERE question_id = :q AND text = :o", n=new, q=qid, o=old)

    # New questions (skipped if already there)
    for which, fig, text, start, answers in NEW_QUESTIONS:
        if one("SELECT count(*) FROM question WHERE chapter_id = :c AND text = :t", c=chapter_id, t=text):
            continue
        qid = one("INSERT INTO question (text, chapter_id, topic_id, video_start, figure) "
                  "VALUES (:t, :c, :tp, :v, CAST(:f AS JSON)) RETURNING id",
                  t=text, c=chapter_id, tp=topics[which], v=start, f=json.dumps(FIGURES[fig]) if fig else None)
        for answer, correct in answers:
            run("INSERT INTO answer (text, question_id, is_correct) VALUES (:t, :q, :c)", t=answer, q=qid, c=correct)


def downgrade():
    # Not reversible once students have answered the new questions; restore from a backup if needed.
    pass
