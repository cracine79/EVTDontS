"""Check the AI FRQ grader against hand-scored answers.

    ../.venv/bin/python frq_grading_test.py                        # Haiku, default effort
    ../.venv/bin/python frq_grading_test.py --model claude-sonnet-5-5
    ../.venv/bin/python frq_grading_test.py --effort low --runs 3  # repeat to check it's consistent

Reads seed_files/frq_grading_tests/<chapter>.json (each item: an answer, the student's earlier answers
it builds on, for graph FRQs a description of the student's graph, and the owner's score), grades every item, and prints each disagreement, the agreement
rate and the cost. Needs ANTHROPIC_API_KEY (in backend/.env, the project root .env, or the environment).
"""
import argparse
import json
import os
import sys
from concurrent.futures import ThreadPoolExecutor

from dotenv import load_dotenv

HERE = os.path.dirname(os.path.abspath(__file__))
load_dotenv(os.path.join(HERE, '.env'))           # backend/.env
load_dotenv(os.path.join(HERE, '..', '.env'))     # or the project root

from config import DevConfig  # noqa: E402
from main import create_app  # noqa: E402
from models import Chapter, Frq  # noqa: E402
import frq_grader  # noqa: E402

def cost(model, u):
    return frq_grader.cost_usd(model, u)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--chapter', default='3.1')
    ap.add_argument('--model', default=frq_grader.DEFAULT_MODEL)
    ap.add_argument('--effort', default=frq_grader.DEFAULT_EFFORT)
    ap.add_argument('--runs', type=int, default=1)
    args = ap.parse_args()

    if not os.getenv('ANTHROPIC_API_KEY'):
        sys.exit('ANTHROPIC_API_KEY is not set. Add it to backend/.env.')

    with open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'seed_files', 'frq_grading_tests',
                           f'{args.chapter}.json')) as f:
        test = json.load(f)

    app = create_app(DevConfig)
    with app.app_context():
        chapter = Chapter.query.filter_by(name=test['chapter']).first()
        frqs = {f.title: f for f in Frq.query.filter_by(chapter_id=chapter.id).all()}
        for f in frqs.values():
            list(f.parts)  # load before the threads use them

        def run(item):
            frq = frqs[item['frq']]
            answers = dict(item['earlier_answers'], **{item['part']: item['answer']})
            result, usage = frq_grader.grade_frq(frq, answers, [item['part']], args.model, args.effort,
                                                 graph_summary=item.get('graph_summary'))
            return item, result[item['part']], usage

        total_cost, rows = 0.0, []
        for run_no in range(args.runs):
            with ThreadPoolExecutor(max_workers=6) as pool:
                for item, got, usage in pool.map(run, test['items']):
                    total_cost += cost(args.model, usage)
                    rows.append((run_no, item, got))

    n = len(rows)
    agree = sum(got['earned'] == item['earned'] for _, item, got in rows)
    print(f'\nModel {args.model}, effort {args.effort}, {args.runs} run(s) of {len(test["items"])} answers\n')
    for run_no, item, got in sorted(rows, key=lambda r: (r[1]['id'], r[0])):
        if got['earned'] != item['earned']:
            yours = 'Earned' if item['earned'] else 'Not earned'
            ai = 'Earned' if got['earned'] else 'Not earned'
            print(f'DISAGREE {item["id"]} (run {run_no + 1}): you {yours}, AI {ai}')
            print(f'   answer:   {item["answer"]}')
            print(f'   feedback: {got["feedback"]}\n')
    print(f'Agreement: {agree}/{n} ({agree / n:.0%})')
    print(f'Cost: ${total_cost:.4f} total, ${total_cost / n:.5f} per graded part')


if __name__ == '__main__':
    main()
