"""Chapter 3.3: thirteen new questions, two subtopics, one question cut, one fix

Reviewed and approved in the "Chapter 3.3 Question Review" doc (2026-11-30):
  * "PED and Total Revenue" becomes "Predicting Revenue from Elasticity"; "Calculating Total Revenue" is new.
  * Cut (Unit 3 plan): the unit elastic total revenue question, with students' answers and topic progress.
  * The 3.1 cheese question stays in 3.1 (decided in review, overriding the plan's move).
  * Fix 3: the perfectly elastic supply-increase question's rewatch time moves from 7:30 to 3:12.
  * New: ten total revenue calculation questions (one table, four on demand graphs) and three prediction questions.

Matched by chapter name, topic name and question text (ids differ between local and live databases);
each step is a no-op once applied.

Revision ID: b8d2f6a4c9e1
Revises: a4c8e2f6b1d9
Create Date: 2026-11-30
"""
import json

from alembic import op
import sqlalchemy as sa

revision = 'b8d2f6a4c9e1'
down_revision = 'a4c8e2f6b1d9'
branch_labels = None
depends_on = None

CHAPTER = '3.3 PED and Total Revenue'
PREDICT = ('PED and Total Revenue', 'Predicting Revenue from Elasticity')
CALC = 'Calculating Total Revenue'

CUT = 'When demand is unit elastic, which of the following is true about changes in price and total revenue?'

FIX3 = ('If the demand for product Y is perfectly elastic and the supply of product Y increases, which of the '
        'following will occur in the market for product Y?')
FIX3_OLD_START, FIX3_NEW_START = 450, 192

DEMAND = {'label': 'Demand', 'points': [[0.5, 9.5], [9.5, 0.5]], 'color': 'demand', 'labelAt': [8.2, 2.6]}
AXES = {'x': {'label': 'Quantity', 'max': 10}, 'y': {'label': 'Price', 'max': 10}}

FIGURES = {
    'SCHEDULE': {'type': 'table', 'columns': ['Price', 'Quantity demanded'],
                 'rows': [['$10', 20], ['$8', 30], ['$6', 45], ['$4', 55], ['$2', 70]]},
    'POINTS': {'type': 'graph',
               'alt': 'A downward-sloping demand curve with point A at a price of $8 and quantity of 2, and point B '
                      'at a price of $4 and quantity of 6.',
               **AXES,
               'xTicks': [[2, '2'], [6, '6']], 'yTicks': [[8, '$8'], [4, '$4']],
               'curves': [DEMAND],
               'guides': [[[0, 8], [2, 8], [2, 0]], [[0, 4], [6, 4], [6, 0]]],
               'points': [{'at': [2, 8], 'label': 'A', 'pos': 'ne', 'dot': True},
                          {'at': [6, 4], 'label': 'B', 'pos': 'ne', 'dot': True}]},
    'RECT': {'type': 'graph',
             'alt': 'A downward-sloping demand curve. At price P1 consumers buy quantity Q1, and the rectangle from '
                    'the origin to price P1 and quantity Q1 is shaded.',
             **AXES,
             'xTicks': [[4, 'Q1']], 'yTicks': [[6, 'P1']],
             'curves': [DEMAND],
             'areas': [{'points': [[0, 0], [4, 0], [4, 6], [0, 6]], 'color': 'supply'}],
             'guides': [[[0, 6], [4, 6], [4, 0]]]},
    'ABC': {'type': 'graph',
            'alt': 'A downward-sloping demand curve. Price rises from P1 to P2 and quantity demanded falls from Q1 '
                   'to Q2. Area A is the rectangle between P1 and P2 up to Q2; area B is the rectangle below P1 up '
                   'to Q2; area C is the rectangle below P1 between Q2 and Q1.',
            **AXES,
            'xTicks': [[5, 'Q2'], [7, 'Q1']], 'yTicks': [[5, 'P2'], [3, 'P1']],
            'curves': [DEMAND],
            'areas': [{'points': [[0, 3], [5, 3], [5, 5], [0, 5]], 'color': 'green', 'label': 'A'},
                      {'points': [[0, 0], [5, 0], [5, 3], [0, 3]], 'color': 'supply', 'label': 'B'},
                      {'points': [[5, 0], [7, 0], [7, 3], [5, 3]], 'color': 'orange', 'label': 'C'}],
            'guides': [[[0, 5], [5, 5], [5, 0]], [[0, 3], [7, 3], [7, 0]]]},
}

ABC_SETUP = ('On the graph, the price of a good rises from P1 to P2, and the quantity demanded falls from Q1 to Q2. ')

# (topic, figure key or None, text, video_start seconds, [(answer, is_correct), ...]) in A-E order
NEW_QUESTIONS = [
    ('calc', None, "A coffee shop sells 120 cups of coffee a day at a price of $2 per cup. What is the coffee shop's "
                   "daily total revenue?", 49,
     [('$60', False), ('$122', False), ('$240', True), ('$1,200', False), ('$2,400', False)]),
    ('calc', None, 'A coffee shop raises the price of a cup of coffee from $2.00 to $2.50, and the quantity of coffee '
                   'demanded falls from 100 cups to 90 cups a day. Which of the following describes the change in '
                   "the coffee shop's total revenue?", 151,
     [('Total revenue decreases by $25.', False), ('Total revenue increases by $25.', True),
      ('Total revenue increases by $50.', False), ('Total revenue decreases by $10.', False),
      ('Total revenue does not change.', False)]),
    ('calc', None, 'A diner cuts the price of a milkshake from $6.00 to $4.50 and sells 160 milkshakes a night instead '
                   'of 100. Which of the following correctly describes demand for milkshakes and the change in total '
                   'revenue?', 421,
     [('Demand is inelastic, and total revenue falls by $120.', False),
      ('Demand is inelastic, and total revenue rises by $120.', False),
      ('Demand is elastic, and total revenue falls by $120.', False),
      ('Demand is elastic, and total revenue rises by $120.', True),
      ('Demand is elastic, and total revenue does not change.', False)]),
    ('calc', 'SCHEDULE', 'The table shows the demand schedule for a good. At which price is total revenue the '
                         'greatest?', 195,
     [('$10', False), ('$8', False), ('$6', True), ('$4', False), ('$2', False)]),
    ('calc', 'POINTS', 'The graph shows the demand curve for a good. If the price falls from $8 (point A) to $4 '
                       '(point B), total revenue will', 195,
     [('decrease from $24 to $16', False), ('increase from $16 to $24', True), ('decrease from $16 to $8', False),
      ('increase from $16 to $48', False),
      ('not change, because the price fell by as much as the quantity rose', False)]),
    ('calc', 'RECT', 'On the graph, consumers buy quantity Q1 at price P1. The shaded area represents', 195,
     [('consumer surplus', False), ('producer surplus', False), ("the firm's total revenue at price P1", True),
      ('the price elasticity of demand at price P1', False), ('the quantity demanded at price P1', False)]),
    ('calc', 'ABC', ABC_SETUP + 'Which area represents total revenue after the price increase?', 195,
     [('A', False), ('B', False), ('A + B', True), ('B + C', False), ('A + B + C', False)]),
    ('calc', 'ABC', ABC_SETUP + 'If demand is inelastic over this price range, which of the following is true?', 192,
     [('Area A is larger than area C, so total revenue rises.', True),
      ('Area C is larger than area A, so total revenue rises.', False),
      ('Area C is larger than area A, so total revenue falls.', False),
      ('Area A is larger than area C, so total revenue falls.', False),
      ('Area B is larger than areas A and C combined, so total revenue does not change.', False)]),
    ('calc', None, 'A restaurant sells 300 milkshakes a night at $5. When it raises the price to $6, it sells 180 '
                   'milkshakes a night. Which of the following gives the price elasticity of demand coefficient and '
                   'the change in total revenue?', 313,
     [('PED: 0.5, Total Revenue: Falls by $420', False), ('PED: 2, Total Revenue: Falls by $420', True),
      ('PED: 2, Total Revenue: Rises by $420', False), ('PED: 0.5, Total Revenue: Rises by $420', False),
      ('PED: 2, Total Revenue: Does not change', False)]),
    ('calc', None, 'A firm cuts the price of its product from $5 to $4, and its total revenue rises from $500 to $560. '
                   'How many units does the firm sell after the price cut, and is demand elastic or inelastic over '
                   'this price range?', 450,
     [('100 units; inelastic', False), ('112 units; inelastic', False), ('140 units; elastic', True),
      ('140 units; inelastic', False), ('125 units; elastic', False)]),

    ('predict', None, "Which of the following would increase a firm's total revenue?<br><br>I. Raising the price when "
                      'demand is inelastic<br>II. Lowering the price when demand is elastic<br>III. Raising the price '
                      'when demand is elastic', 488,
     [('I only', False), ('II only', False), ('III only', False), ('I and II only', True), ('I, II and III', False)]),
    ('predict', None, 'The manager of a coffee shop estimates that the price elasticity of demand coefficient for '
                      "coffee is 0.4. If the manager's goal is to increase total revenue, the manager should", 192,
     [('raise the price, because quantity demanded will fall by a smaller percentage than the price rises', True),
      ('raise the price, because quantity demanded will fall by a larger percentage than the price rises', False),
      ('lower the price, because quantity demanded will rise by a larger percentage than the price falls', False),
      ('lower the price, because quantity demanded will rise by a smaller percentage than the price falls', False),
      ('keep the price the same, because price elasticity of demand does not affect total revenue', False)]),
    ('predict', None, 'Demand for a good has a price elasticity of demand coefficient of 2.5. If the firm lowers its '
                      'price by 10 percent, which of the following will occur?', 463,
     [('Quantity demanded rises by 4 percent, and total revenue falls.', False),
      ('Quantity demanded rises by 25 percent, and total revenue falls.', False),
      ('Quantity demanded rises by 25 percent, and total revenue rises.', True),
      ('Quantity demanded rises by 4 percent, and total revenue rises.', False),
      ('Quantity demanded falls by 25 percent, and total revenue falls.', False)]),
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

    def take_out(qids, from_topic):
        """Subtract these questions' answers from each student's progress in from_topic."""
        rows = conn.execute(sa.text(
            "SELECT user_id, count(*), sum(CASE WHEN is_correct THEN 1 ELSE 0 END) FROM user_performance "
            "WHERE question_id = ANY(:q) GROUP BY user_id"), {'q': list(qids)}).all()
        for user_id, asked, correct in rows:
            run("UPDATE user_topic_progress SET questions_asked = GREATEST(questions_asked - :a, 0), "
                "answered_correctly = GREATEST(LEAST(answered_correctly - :r, questions_asked - :a), 0) "
                "WHERE user_id = :u AND topic_id = :t", a=asked, r=correct, u=user_id, t=from_topic)
        run("DELETE FROM user_topic_progress WHERE topic_id = :t AND questions_asked = 0", t=from_topic)

    # Topics
    run("UPDATE question_topic SET name = :new WHERE chapter_id = :c AND name = :old",
        new=PREDICT[1], old=PREDICT[0], c=chapter_id)
    topics = {'predict': topic(PREDICT[1]), 'calc': topic(CALC)}

    # Cut the unit elastic question, with answers and progress
    cut = conn.execute(sa.text("SELECT id, topic_id FROM question WHERE chapter_id = :c AND text = :t"),
                       {'c': chapter_id, 't': CUT}).all()
    if cut:
        qids = [r[0] for r in cut]
        for t in {r[1] for r in cut}:
            take_out([r[0] for r in cut if r[1] == t], t)
        run("DELETE FROM user_performance WHERE question_id = ANY(:q)", q=qids)
        run("DELETE FROM answer WHERE question_id = ANY(:q)", q=qids)
        run("DELETE FROM question WHERE id = ANY(:q)", q=qids)

    # Fix 3
    run("UPDATE question SET video_start = :new WHERE chapter_id = :c AND text = :t AND video_start = :old",
        new=FIX3_NEW_START, old=FIX3_OLD_START, c=chapter_id, t=FIX3)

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
