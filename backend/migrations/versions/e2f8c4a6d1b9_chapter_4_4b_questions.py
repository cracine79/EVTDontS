"""Chapter 4.4b: eighteen new questions, two subtopics, one cut, one reworded answer, two new graphs

Reviewed and approved in the "Chapter 4.4b Question Review" doc (2026-11-30):
  * Fix 1: "Agricultural Price Floors" -> "Surpluses and Government Purchases" (keeps its four surplus and cost
    questions); the worse-off, farmers' revenue and overallocation questions move to "Stakeholders, Deadweight Loss
    and Efficiency", with their progress.
  * Fix 2: the foreign-farmers question is cut (the video never says who exports hurt), with its answers and progress.
  * Fix 3: "Taxpayers" -> "The government, funded by taxpayers" in the who-bears-the-cost question.
  * New: eight on surpluses and government purchases, ten on stakeholders, deadweight loss and efficiency.
  * Two new figures: Graph 1 (the video's corn market, $8 / 300 bushels, $10 floor) and Graph 2 (lettered),
    plus a wheat schedule table.

Matched by chapter name, topic name and question text (ids differ between local and live databases);
each step is a no-op once applied.

Revision ID: e2f8c4a6d1b9
Revises: d9e3b7f1a4c6
Create Date: 2026-11-30
"""
import json

from alembic import op
import sqlalchemy as sa

revision = 'e2f8c4a6d1b9'
down_revision = 'd9e3b7f1a4c6'
branch_labels = None
depends_on = None

CHAPTER = '4.4b Agricultural Price Floors'
OLD_TOPIC = 'Agricultural Price Floors'
TOPICS = {
    'surp': 'Surpluses and Government Purchases',
    'stake': 'Stakeholders, Deadweight Loss and Efficiency',
}

# Fix 1: (destination, stem pattern)
MOVING = [
    ('stake', 'Which group is most clearly made worse off by an agricultural price floor?'),
    ('stake', "When the government maintains an agricultural price floor by buying the surplus, what happens to "
              "farmers' total revenue?"),
    ('stake', 'Compared to the free market equilibrium, an agricultural price floor maintained by government '
              'purchases will lead to'),
]

# Fix 2
CUT = 'If the government sells its surplus of a crop on world markets at low prices%'

# Fix 3: (stem pattern, old answer, new answer)
ANSWER_FIX = ('Who ultimately bears the cost of the government purchasing the surplus%',
              'Taxpayers', 'The government, funded by taxpayers')


def dot(at, label, pos):
    return {'at': at, 'label': label, 'pos': pos, 'dot': True, 'color': 'black'}


FIGURES = {
    'graph1': {
        'type': 'graph',
        'alt': 'Market for corn. Demand slopes down from $14 and supply slopes up from $2; they cross at $8 and 300 '
               'bushels. A dashed price floor at $10 meets demand at 200 bushels and supply at 400 bushels. At 200 '
               'bushels supply is at $6, and at 400 bushels demand is at $6.',
        'x': {'label': 'Quantity of corn\n(bushels)', 'max': 700}, 'y': {'label': 'Price ($ per bushel)', 'max': 16},
        'origin': '0',
        'curves': [{'label': 'Demand', 'points': [[0, 14], [600, 2]], 'color': 'demand'},
                   {'label': 'Supply', 'points': [[0, 2], [600, 14]], 'color': 'supply'},
                   {'label': 'Price floor', 'points': [[0, 10], [640, 10]], 'dashed': True, 'labelAt': [470, 10.9]}],
        'guides': [[[0, 8], [300, 8]], [[300, 8], [300, 0]], [[200, 10], [200, 0]], [[400, 10], [400, 0]],
                   [[0, 6], [400, 6]]],
        'xTicks': [[100, '100'], [200, '200'], [300, '300'], [400, '400'], [500, '500'], [600, '600']],
        'yTicks': [[2, '2'], [4, '4'], [6, '6'], [8, '8'], [10, '10'], [12, '12'], [14, '14']],
    },
    'graph2': {
        'type': 'graph',
        'alt': 'Market for an agricultural good. Demand slopes down from P5 and supply slopes up from P1; they cross at '
               'point C, at price P3 and quantity Q2. A dashed price floor at P4 meets demand at point A (quantity Q1) '
               'and supply at point B (quantity Q3). Point D is on demand at quantity Q3 and price P2.',
        'x': {'label': 'Quantity', 'max': 10}, 'y': {'label': 'Price', 'max': 10}, 'origin': '0',
        'curves': [{'label': 'Demand', 'points': [[0, 9], [8.5, 0.5]], 'color': 'demand'},
                   {'label': 'Supply', 'points': [[0, 1], [8.5, 9.5]], 'color': 'supply'},
                   {'label': 'Price floor', 'points': [[0, 7], [9, 7]], 'dashed': True, 'labelAt': [7.4, 7.5]}],
        'guides': [[[0, 5], [4, 5]], [[0, 3], [6, 3]], [[2, 7], [2, 0]], [[4, 5], [4, 0]], [[6, 7], [6, 0]]],
        'xTicks': [[2, 'Q1'], [4, 'Q2'], [6, 'Q3']],
        'yTicks': [[9, 'P5'], [7, 'P4'], [5, 'P3'], [3, 'P2'], [1, 'P1']],
        'points': [dot([2, 7], 'A', 'nw'), dot([6, 7], 'B', 'nw'), dot([4, 5], 'C', 'e'), dot([6, 3], 'D', 'ne')],
    },
    'schedule': {
        'type': 'table',
        'columns': ['Price per bushel', 'Quantity demanded (bushels)', 'Quantity supplied (bushels)'],
        'rows': [['$7', '40', '100'], ['$6', '50', '90'], ['$5', '60', '80'], ['$4', '70', '70'], ['$3', '80', '60']],
    },
}

G1 = 'The diagram shows the market for corn with a price floor of $10 per bushel. '
G2 = 'The diagram shows the market for an agricultural good with a price floor at P4. '

# (topic, figure key or None, text, video_start seconds, [(answer, is_correct), ...]) in A-E order
NEW_QUESTIONS = [
    ('surp', None, 'Which of the following best describes a price floor on an agricultural good?', 456,
     [('A legal minimum price at which the good can be bought or sold', True),
      ('A legal maximum price at which the good can be bought or sold', False),
      ('The price at which quantity demanded equals quantity supplied', False),
      ('A payment the government gives farmers for each unit they produce', False),
      ('The lowest price at which any farmer is willing to sell', False)]),
    ('surp', None, 'The equilibrium price of corn is $8 per bushel. The government sets a price floor of $10 per '
                   'bushel. Which of the following will occur?<br><br>'
                   'I. The quantity of corn supplied increases<br>'
                   'II. The quantity of corn demanded decreases<br>'
                   'III. The demand for corn shifts to the left', 158,
     [('I only', False), ('II only', False), ('I and II only', True), ('II and III only', False),
      ('I, II and III', False)]),
    ('surp', 'graph1', G1 + 'What is the size of the surplus?', 149,
     [('100 bushels', False), ('200 bushels', True), ('300 bushels', False), ('400 bushels', False),
      ('600 bushels', False)]),
    ('surp', 'graph1', G1 + 'If the government buys the surplus, how much does it spend?', 262,
     [('$1,000', False), ('$1,600', False), ('$2,000', True), ('$2,400', False), ('$4,000', False)]),
    ('surp', 'graph2', G2 + 'What is the size of the surplus?', 149,
     [('Q2 − Q1', False), ('Q3 − Q2', False), ('Q3 − Q1', True), ('Q3', False), ('P4 − P3', False)]),
    ('surp', 'graph2', G2 + 'If the government buys the surplus, which area represents government spending?', 350,
     [('P4, B, Q3, 0', False), ('A, B, Q3, Q1', True), ('P4, A, Q1, 0', False), ('A, B, C', False),
      ('P4, B, P1', False)]),
    ('surp', None, 'The government buys the surplus created by a price floor on corn. Which of the following would NOT '
                   'help maintain the price floor?', 193,
     [('Storing the corn in government warehouses', False), ('Shipping the corn overseas', False),
      ('Selling the corn to domestic buyers right away', True), ('Destroying the corn', False),
      ('Releasing the corn at a later date when there is no surplus', False)]),
    ('surp', 'schedule', 'The table shows the demand and supply schedules for wheat. If the government sets a price '
                         'floor of $6 per bushel and buys the surplus, how much does it spend?', 262,
     [('$160', False), ('$240', True), ('$280', False), ('$300', False), ('$540', False)]),

    ('stake', 'graph1', G1 + 'Compared with no price floor, what happens to consumer surplus?', 286,
     [('It decreases by $500.', True), ('It decreases by $400.', False), ('It decreases by $900.', False),
      ('It increases by $500.', False), ('It does not change.', False)]),
    ('stake', 'graph1', G1 + 'If the government buys the surplus, what happens to producer surplus compared with no '
                             'price floor?', 311,
     [('It increases by $200.', False), ('It increases by $400.', False), ('It increases by $700.', True),
      ('It increases by $1,600.', False), ('It decreases by $500.', False)]),
    ('stake', 'graph1', G1 + "If the government buys the surplus, what happens to farmers' total revenue?", 232,
     [('It increases from $2,000 to $2,400.', False), ('It increases from $2,400 to $4,000.', True),
      ('It increases from $3,000 to $4,000.', False), ('It decreases from $2,400 to $2,000.', False),
      ('It does not change.', False)]),
    ('stake', 'graph2', G2 + 'Which area represents consumer surplus?', 286,
     [('P5, C, P3', False), ('P5, A, P4', True), ('P4, B, P1', False), ('A, B, C', False), ('P5, B, P4', False)]),
    ('stake', 'graph2', G2 + 'If the government buys the surplus, which area represents producer surplus?', 311,
     [('P3, C, P1', False), ('P4, A, P1', False), ('P4, B, P1', True), ('A, B, C', False), ('P5, A, P4', False)]),
    ('stake', 'graph2', 'The diagram shows the market for an agricultural good. Before a price floor is set, which '
                        'area represents consumer surplus?', 276,
     [('P5, C, P3', True), ('P5, A, P4', False), ('P3, C, P1', False), ('A, B, C', False), ('P5, B, P4', False)]),
    ('stake', 'graph2', G2 + 'If the government buys the surplus, what are the marginal benefit and marginal cost of '
                             'the last unit produced?', 425,
     [('Marginal benefit P3, marginal cost P3', False), ('Marginal benefit P4, marginal cost P2', False),
      ('Marginal benefit P2, marginal cost P4', True), ('Marginal benefit P4, marginal cost P4', False),
      ('Marginal benefit P5, marginal cost P1', False)]),
    ('stake', None, 'The government sets a price floor on corn above the equilibrium price and buys the surplus. Which '
                    'of the following are made worse off?<br><br>'
                    'I. Consumers of corn<br>'
                    'II. Corn farmers<br>'
                    'III. The government', 220,
     [('I only', False), ('II only', False), ('I and III only', True), ('II and III only', False),
      ('I, II and III', False)]),
    ('stake', None, 'When the government sets an agricultural price floor and buys the surplus, the sum of consumer and '
                    'producer surplus increases. Which of the following best explains why there is still deadweight '
                    'loss?', 340,
     [("The cost of the government's purchases must be subtracted, and it is larger than the gain in consumer and "
       "producer surplus.", True),
      ('Consumers buy more of the good than at equilibrium.', False),
      ('Producers sell less of the good than at equilibrium.', False),
      ('The demand for the good shifts to the left.', False),
      ('The government sells the surplus back to domestic consumers.', False)]),
    ('stake', None, 'The government sets an agricultural price floor above equilibrium and buys the surplus. At the '
                    'quantity produced, which of the following is true?', 428,
     [('Marginal benefit equals marginal cost, so the market is allocatively efficient.', False),
      ('Marginal benefit exceeds marginal cost, so there is an underallocation of resources to the good.', False),
      ('Marginal cost exceeds marginal benefit, so there is an overallocation of resources to the good.', True),
      ('Marginal cost exceeds marginal benefit, so there is an underallocation of resources to the good.', False),
      ('Marginal benefit exceeds marginal cost, so there is an overallocation of resources to the good.', False)]),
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

    # Fix 1: rename (progress stays with the topic id), add one topic
    run("UPDATE question_topic SET name = :new WHERE chapter_id = :c AND name = :old",
        new=TOPICS['surp'], old=OLD_TOPIC, c=chapter_id)
    topics = {key: topic(name) for key, name in TOPICS.items()}

    # Fix 2: cut the foreign-farmers question with its answers and progress
    cut = [r[0] for r in conn.execute(sa.text(
        "SELECT id FROM question WHERE chapter_id = :c AND text LIKE :t"), {'c': chapter_id, 't': CUT}).all()]
    if cut:
        for t in {one("SELECT topic_id FROM question WHERE id = :q", q=q) for q in cut}:
            take_out([q for q in cut if one("SELECT topic_id FROM question WHERE id = :q", q=q) == t], t)
        run("DELETE FROM user_performance WHERE question_id = ANY(:q)", q=cut)
        run("DELETE FROM answer WHERE question_id = ANY(:q)", q=cut)
        run("DELETE FROM question WHERE id = ANY(:q)", q=cut)

    # Fix 1: move three questions
    for dest, pattern in MOVING:
        qids = [r[0] for r in conn.execute(sa.text(
            "SELECT id FROM question WHERE chapter_id = :c AND topic_id = :f AND text LIKE :t"),
            {'c': chapter_id, 'f': topics['surp'], 't': pattern}).all()]
        move(qids, topics['surp'], topics[dest])

    # Fix 3: reword one answer in place (keeps its A-E position)
    stem, old, new = ANSWER_FIX
    run("UPDATE answer SET text = :n WHERE text = :o "
        "AND question_id IN (SELECT id FROM question WHERE chapter_id = :c AND text LIKE :s)",
        n=new, o=old, c=chapter_id, s=stem)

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
