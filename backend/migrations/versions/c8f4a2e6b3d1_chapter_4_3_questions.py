"""Chapter 4.3: eighteen new questions, three subtopics, one cut, dots on the graph, wording fixes

Reviewed and approved in the "Chapter 4.3 Question Review" doc (2026-11-30):
  * Fix 1: "Price Ceilings" -> "Price Ceilings and Shortages" (keeps its three shortage questions); the producer
    revenue, deadweight loss and consumer surplus questions move to "Surplus, Deadweight Loss and Efficiency", and
    the "NOT expected to be an impact" question to "Black Markets and Non-Price Allocation", with their progress.
  * Fix 2: the ceiling-at-P4 question is cut (a ceiling above equilibrium is not taught), with its answers and progress.
  * Fix 3: points A-G on the graph get black dots; stems drop "above".
  * Fix 4: area labels in the producer-revenue question become "P3, D, Q2, 0".
  * New: six on shortages, seven on surplus/efficiency, five on black markets and allocation.

Matched by chapter name, topic name, image_url and question text (ids differ between local and live databases);
each step is a no-op once applied.

Revision ID: c8f4a2e6b3d1
Revises: b6e2d8f4a1c7
Create Date: 2026-11-30
"""
import json

from alembic import op
import sqlalchemy as sa

revision = 'c8f4a2e6b3d1'
down_revision = 'b6e2d8f4a1c7'
branch_labels = None
depends_on = None

CHAPTER = '4.3 Price Ceilings'
OLD_TOPIC = 'Price Ceilings'
TOPICS = {
    'short': 'Price Ceilings and Shortages',
    'surplus': 'Surplus, Deadweight Loss and Efficiency',
    'black': 'Black Markets and Non-Price Allocation',
}

# Fix 1: (destination, stem pattern)
MOVING = [
    ('surplus', '%If a price ceiling is implemented at P2, which of the following is true?'),
    ('surplus', '%which area represents total loss of social surplus/deadweight loss after implementation%'),
    ('surplus', '%if there is a price ceiling set at P2, consumer surplus will be represented by the area'),
    ('black', 'Which of the following is NOT expected to be an impact of implementing a price ceiling?'),
]

# Fix 2
CUT = '%which of the following will result from the government setting a price ceiling at P4?'

PICTURE = 'https://evtds-seeds.s3.us-east-2.amazonaws.com/PCPFFinalpng.png'


def dot(at, label, pos):
    return {'at': at, 'label': label, 'pos': pos, 'dot': True, 'color': 'black'}


FIGURES = {
    # Fix 3: the existing figure with dots on A-G
    'graph1': {
        'type': 'graph',
        'alt': 'Supply and demand graph. Demand slopes down from P5 and supply slopes up from P1; they cross at point '
               'D, at price P3 and quantity Q2. At price P4, point A is on demand at Q1 and point B is on supply at Q3. '
               'At price P2, point E is on supply at Q1, point F is below D at Q2, and point G is on demand at Q3. '
               'Point C is at price P3 and quantity Q1.',
        'x': {'label': 'Quantity', 'max': 10}, 'y': {'label': 'Price', 'max': 10}, 'origin': '0',
        'curves': [{'label': 'Demand', 'points': [[0, 9], [8.5, 0.5]], 'color': 'demand'},
                   {'label': 'Supply', 'points': [[0, 1], [8.5, 9.5]], 'color': 'supply'}],
        'guides': [[[0, 7], [6, 7]], [[0, 5], [4, 5]], [[0, 3], [6, 3]], [[2, 7], [2, 0]], [[4, 5], [4, 0]],
                   [[6, 7], [6, 0]]],
        'xTicks': [[2, 'Q1'], [4, 'Q2'], [6, 'Q3']],
        'yTicks': [[9, 'P5'], [7, 'P4'], [5, 'P3'], [3, 'P2'], [1, 'P1']],
        'points': [dot([2, 7], 'A', 'ne'), dot([6, 7], 'B', 'e'), dot([2, 5], 'C', 'nw'), dot([4, 5], 'D', 'n'),
                   dot([2, 3], 'E', 'nw'), dot([4, 3], 'F', 'nw'), dot([6, 3], 'G', 'ne')],
    },
    'graph2': {
        'type': 'graph',
        'alt': 'Demand slopes down from $100 and Supply slopes up from the origin; they cross at $50 and quantity 50. '
               'A price ceiling at $30 is a dashed horizontal line. At $30, quantity supplied is 30 and quantity '
               'demanded is 70. Demand is at $70 at quantity 30.',
        'x': {'label': 'Quantity', 'max': 100}, 'y': {'label': 'Price ($)', 'max': 110}, 'origin': '0',
        'curves': [{'label': 'Demand', 'points': [[0, 100], [95, 5]], 'color': 'demand'},
                   {'label': 'Supply', 'points': [[0, 0], [95, 95]], 'color': 'supply'},
                   {'label': 'Price ceiling', 'points': [[0, 30], [95, 30]], 'dashed': True, 'labelAt': [86, 34]}],
        'guides': [[[0, 70], [30, 70]], [[0, 50], [50, 50]], [[30, 70], [30, 0]], [[50, 50], [50, 0]],
                   [[70, 30], [70, 0]]],
        'xTicks': [[30, '30'], [50, '50'], [70, '70']],
        'yTicks': [[100, '100'], [70, '70'], [50, '50'], [30, '30']],
    },
    'schedule': {
        'type': 'table',
        'columns': ['Price', 'Quantity demanded', 'Quantity supplied'],
        'rows': [['$12', '10', '50'], ['$10', '20', '40'], ['$8', '30', '30'], ['$6', '40', '20'], ['$4', '50', '10']],
    },
}

# Fix 3: stems drop "above"
TEXT_FIXES = [('The above diagram', 'The diagram'), ('diagram above', 'diagram')]
# Fix 4
ANSWER_FIX = ('P3,D,Q2,0', 'P3, D, Q2, 0')

G1 = 'The diagram shows the market for a good. '
G2 = 'The diagram shows the market for a good with a price ceiling at $30. '
MBMC = [('Marginal benefit equals marginal cost, so the market is allocatively efficient.', False),
        ('Marginal benefit exceeds marginal cost, so there is an underallocation of resources to the good.', True),
        ('Marginal cost exceeds marginal benefit, so there is an overallocation of resources to the good.', False),
        ('Marginal benefit exceeds marginal cost, so there is an overallocation of resources to the good.', False),
        ('Marginal cost exceeds marginal benefit, so there is an underallocation of resources to the good.', False)]

# (topic, figure key or None, text, video_start seconds, [(answer, is_correct), ...]) in A-E order
NEW_QUESTIONS = [
    ('short', None, 'Which of the following best describes a price ceiling?', 166,
     [('A legal maximum price, set by the government, at which sellers are allowed to sell a good', True),
      ('A legal minimum price, set by the government, at which sellers are allowed to sell a good', False),
      ('A per-unit tax that raises the price consumers pay for a good', False),
      ('The highest price any consumer in the market is willing to pay for a good', False),
      ('The price at which quantity demanded equals quantity supplied', False)]),
    ('short', 'schedule', 'The table shows the demand and supply schedules for a good. If the government sets a price '
                          'ceiling of $6, which of the following is true?', 260,
     [('There is a shortage of 20 units, and 20 units are sold.', True),
      ('There is a shortage of 20 units, and 40 units are sold.', False),
      ('There is a shortage of 10 units, and 30 units are sold.', False),
      ('There is a surplus of 20 units, and 20 units are sold.', False),
      ('There is a shortage of 40 units, and 20 units are sold.', False)]),
    ('short', 'graph1', G1 + 'If a price ceiling is set at P2, what is the size of the resulting shortage?', 268,
     [('Q2 − Q1', False), ('Q3 − Q1', True), ('Q3 − Q2', False), ('Q1', False), ('P3 − P2', False)]),
    ('short', 'graph2', G2 + 'What is the size of the shortage?', 268,
     [('20', False), ('30', False), ('40', True), ('50', False), ('70', False)]),
    ('short', None, 'In a city, the government sets a price ceiling on apartment rents below the equilibrium rent. '
                    'Which of the following best explains why fewer apartments are rented out?', 242,
     [('At the lower legal rent, some landlords decide renting is not worth it and use or sell their apartments '
       'instead.', True),
      ('The demand for apartments decreases because rents are lower.', False),
      ('The supply curve for apartments shifts to the left because landlords must pay the government.', False),
      ('Renters no longer want apartments because they expect a shortage.', False),
      ('Landlords rent out more apartments to make up for the lower rent.', False)]),
    ('short', None, 'The government sets a price ceiling below the equilibrium price of gasoline. Which of the '
                    'following will occur?<br><br>'
                    'I. Quantity demanded of gasoline increases<br>'
                    'II. Quantity supplied of gasoline decreases<br>'
                    'III. The demand curve for gasoline shifts to the right', 268,
     [('I only', False), ('II only', False), ('I and II only', True), ('II and III only', False),
      ('I, II and III', False)]),

    ('surplus', None, 'A city introduces rent control, setting a maximum rent below the equilibrium rent. Which group '
                      'is definitely made worse off?', 417,
     [('All renters', False), ('Renters who rent an apartment at the controlled rent', False),
      ('All landlords', True),
      ('Only renters who were not willing to pay the original equilibrium rent', False),
      ('No group, since rents are lower for everyone', False)]),
    ('surplus', 'graph1', G1 + 'If a price ceiling is set at P2, which area represents producer surplus?', 509,
     [('P3, D, P1', False), ('P2, E, P1', True), ('P3, C, E, P2', False), ('P2, G, P1', False), ('A, D, E', False)]),
    ('surplus', 'graph2', G2 + 'Compared with no price ceiling, what happens to consumer surplus?', 480,
     [('Consumer surplus increases by $400.', True), ('Consumer surplus decreases by $400.', False),
      ('Consumer surplus increases by $1,200.', False), ('Consumer surplus decreases by $800.', False),
      ('Consumer surplus does not change.', False)]),
    ('surplus', 'graph2', G2 + 'What is the deadweight loss resulting from the price ceiling?', 538,
     [('$200', False), ('$400', True), ('$800', False), ('$1,200', False), ('$1,600', False)]),
    ('surplus', None, 'The government sets a price ceiling below the equilibrium price in a market with no '
                      'externalities. At the quantity now sold, which of the following is true?', 620, MBMC),
    ('surplus', 'graph1', G1 + 'If a price ceiling is set at P2, what are the marginal benefit and marginal cost of the '
                               'last unit sold?', 613,
     [('Marginal benefit P3, marginal cost P3', False), ('Marginal benefit P2, marginal cost P4', False),
      ('Marginal benefit P4, marginal cost P2', True), ('Marginal benefit P5, marginal cost P1', False),
      ('Marginal benefit P4, marginal cost P3', False)]),
    ('surplus', None, 'The government sets a price ceiling below the equilibrium price of a good. Which of the '
                      'following must be true?<br><br>'
                      'I. Producer surplus decreases<br>'
                      'II. Consumer surplus increases<br>'
                      'III. Social surplus decreases', 557,
     [('I only', False), ('II only', False), ('I and III only', True), ('II and III only', False),
      ('I, II and III', False)]),

    ('black', None, 'The government sets a price ceiling of $50 on concert tickets. A fan who wants a ticket secretly '
                    'pays a seller $120 for one. This is an example of', 683,
     [('a black market', True), ('a non-price method of allocation', False), ('a price floor', False),
      ('allocative efficiency', False), ('a surplus of concert tickets', False)]),
    ('black', None, 'Which of the following best explains why black markets can arise when a price ceiling is set '
                    'below the equilibrium price?', 663,
     [('Because of the shortage, some consumers willing to pay more than the ceiling price cannot get the good '
       'legally.', True),
      ('Because of the surplus, sellers must find illegal buyers for their unsold goods.', False),
      ('Because the ceiling raises the price, consumers look for cheaper sellers.', False),
      ('Because the government buys the extra output and resells it.', False),
      ('Because demand for the good decreases after the ceiling is set.', False)]),
    ('black', None, 'In a market with no price ceiling, how is a good allocated among consumers?', 725,
     [('By the price mechanism: those willing and able to pay the price get the good', True),
      ('By a lottery among all interested consumers', False), ('First come, first served', False),
      ("By the seller's favoritism", False), ('Through black markets', False)]),
    ('black', None, 'Which of the following best explains why a price ceiling below equilibrium requires a method of '
                    'allocation other than the price mechanism?', 745,
     [('More consumers are willing to pay the ceiling price than there are units available.', True),
      ('Producers supply more than consumers want to buy at the ceiling price.', False),
      ('The government buys all units of the good and distributes them.', False),
      ('Consumers are no longer willing to pay any price for the good.', False),
      ('The ceiling price is higher than any consumer is willing to pay.', False)]),
    ('black', None, 'Rent control creates a shortage of apartments in a city. Which of the following could landlords '
                    'use to decide who gets an apartment?<br><br>'
                    'I. A lottery<br>'
                    'II. First come, first served<br>'
                    'III. Favoritism toward renters the landlord likes best', 761,
     [('I only', False), ('II only', False), ('I and II only', False), ('II and III only', False),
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

    # Fix 1: rename (progress stays with the topic id), add two topics, move four questions
    run("UPDATE question_topic SET name = :new WHERE chapter_id = :c AND name = :old",
        new=TOPICS['short'], old=OLD_TOPIC, c=chapter_id)
    topics = {key: topic(name) for key, name in TOPICS.items()}

    # Fix 2: cut the ceiling at P4 with its answers and progress
    cut = [r[0] for r in conn.execute(sa.text(
        "SELECT id FROM question WHERE chapter_id = :c AND text LIKE :t"), {'c': chapter_id, 't': CUT}).all()]
    if cut:
        for t in {one("SELECT topic_id FROM question WHERE id = :q", q=q) for q in cut}:
            take_out([q for q in cut if one("SELECT topic_id FROM question WHERE id = :q", q=q) == t], t)
        run("DELETE FROM user_performance WHERE question_id = ANY(:q)", q=cut)
        run("DELETE FROM answer WHERE question_id = ANY(:q)", q=cut)
        run("DELETE FROM question WHERE id = ANY(:q)", q=cut)

    for dest, pattern in MOVING:
        qids = [r[0] for r in conn.execute(sa.text(
            "SELECT id FROM question WHERE chapter_id = :c AND topic_id = :f AND text LIKE :t"),
            {'c': chapter_id, 'f': topics['short'], 't': pattern}).all()]
        move(qids, topics['short'], topics[dest])

    # Fix 3: dots on the graph; stems drop "above"
    run("UPDATE question SET figure = CAST(:f AS JSON) WHERE chapter_id = :c AND image_url = :u",
        f=json.dumps(FIGURES['graph1']), c=chapter_id, u=PICTURE)
    for old, new in TEXT_FIXES:
        run("UPDATE question SET text = replace(text, :o, :n) WHERE chapter_id = :c", o=old, n=new, c=chapter_id)

    # Fix 4
    run("UPDATE answer SET text = replace(text, :o, :n) "
        "WHERE question_id IN (SELECT id FROM question WHERE chapter_id = :c)",
        o=ANSWER_FIX[0], n=ANSWER_FIX[1], c=chapter_id)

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
