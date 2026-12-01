"""Chapter 4.4a: sixteen new questions, two subtopics, two new graphs

Reviewed and approved in the "Chapter 4.4a Question Review" doc (2026-11-30):
  * Fix 1: "Price Floors - Minimum Wage" -> "Labor Markets and Binding Minimum Wages" (keeps its six labor-market
    questions); the benefit, social surplus and black market questions move to "Winners, Losers and Deadweight Loss",
    with their progress.
  * New: seven on labor markets and binding minimum wages, nine on winners, losers and deadweight loss.
  * Two new figures: Graph 1 (Mr. Big's labor market, $12 / 3 workers, $15 minimum wage) and Graph 2 (lettered).

Matched by chapter name, topic name and question text (ids differ between local and live databases);
each step is a no-op once applied.

Revision ID: d9e3b7f1a4c6
Revises: c8f4a2e6b3d1
Create Date: 2026-11-30
"""
import json

from alembic import op
import sqlalchemy as sa

revision = 'd9e3b7f1a4c6'
down_revision = 'c8f4a2e6b3d1'
branch_labels = None
depends_on = None

CHAPTER = '4.4a Price Floors - Minimum Wage'
OLD_TOPIC = 'Price Floors - Minimum Wage'
TOPICS = {
    'labor': 'Labor Markets and Binding Minimum Wages',
    'win': 'Winners, Losers and Deadweight Loss',
}

# Fix 1: (destination, stem pattern)
MOVING = [
    ('win', 'Which group is most likely to benefit from a binding minimum wage?'),
    ('win', 'Which of the following best describes the effect of a binding minimum wage on social surplus?'),
    ('win', 'Why might a binding minimum wage lead to an underground or black market for labor?'),
]


def dot(at, label, pos):
    return {'at': at, 'label': label, 'pos': pos, 'dot': True, 'color': 'black'}


FIGURES = {
    'graph1': {
        'type': 'graph',
        'alt': 'Labor market. Supply of labor slopes up from $3 at 0 workers to $21 at 6 workers; demand for labor '
               'slopes down from $21 at 0 workers to $3 at 6 workers. They cross at a wage of $12 and 3 workers. A '
               'dashed minimum wage line at $15 meets demand at 2 workers and supply at 4 workers.',
        'x': {'label': 'Quantity of labor\n(workers)', 'max': 7}, 'y': {'label': 'Wage ($ per hour)', 'max': 24},
        'origin': '0',
        'curves': [{'label': 'Demand for labor', 'points': [[0, 21], [6, 3]], 'color': 'demand', 'labelAt': [5.2, 8.6]},
                   {'label': 'Supply of labor', 'points': [[0, 3], [6, 21]], 'color': 'supply', 'labelAt': [5.2, 22.6]},
                   {'label': 'Minimum wage', 'points': [[0, 15], [6.6, 15]], 'dashed': True, 'labelAt': [4.6, 16.2]}],
        'guides': [[[0, 12], [3, 12]], [[3, 12], [3, 0]], [[2, 15], [2, 0]], [[4, 15], [4, 0]]],
        'xTicks': [[1, '1'], [2, '2'], [3, '3'], [4, '4'], [5, '5'], [6, '6']],
        'yTicks': [[3, '3'], [6, '6'], [9, '9'], [12, '12'], [15, '15'], [18, '18'], [21, '21']],
    },
    'graph2': {
        'type': 'graph',
        'alt': 'Labor market. Demand for labor slopes down from W5 and supply of labor slopes up from W1; they cross at '
               'point D, at wage W3 and quantity L2. A dashed minimum wage line at W4 meets demand at point A (quantity '
               'L1) and supply at point B (quantity L3). Below A, point C is at W3 and point E is on supply at W2.',
        'x': {'label': 'Quantity of labor', 'max': 10}, 'y': {'label': 'Wage', 'max': 10}, 'origin': '0',
        'curves': [{'label': 'Demand', 'points': [[0, 9], [8.5, 0.5]], 'color': 'demand'},
                   {'label': 'Supply', 'points': [[0, 1], [8.5, 9.5]], 'color': 'supply'},
                   {'label': 'Minimum wage', 'points': [[0, 7], [9, 7]], 'dashed': True, 'labelAt': [7.3, 7.5]}],
        'guides': [[[0, 5], [4, 5]], [[0, 3], [2, 3]], [[2, 7], [2, 0]], [[4, 5], [4, 0]], [[6, 7], [6, 0]]],
        'xTicks': [[2, 'L1'], [4, 'L2'], [6, 'L3']],
        'yTicks': [[9, 'W5'], [7, 'W4'], [5, 'W3'], [3, 'W2'], [1, 'W1']],
        'points': [dot([2, 7], 'A', 'nw'), dot([6, 7], 'B', 'se'), dot([2, 5], 'C', 'nw'), dot([4, 5], 'D', 'e'),
                   dot([2, 3], 'E', 'se')],
    },
}

G1 = 'The diagram shows the labor market in a town'
G2 = 'The diagram shows a labor market with a minimum wage at W4. '

# (topic, figure key or None, text, video_start seconds, [(answer, is_correct), ...]) in A-E order
NEW_QUESTIONS = [
    ('labor', None, 'Which of the following best describes a minimum wage?', 45,
     [('A price floor: the legal minimum wage that firms are allowed to pay workers', True),
      ('A price ceiling: the legal maximum wage that firms are allowed to pay workers', False),
      ('The wage at which the quantity of labor supplied equals the quantity of labor demanded', False),
      ('The lowest wage at which any worker is willing to work', False),
      ('A tax that firms pay for each worker they hire', False)]),
    ('labor', None, 'In a labor market diagram, which of the following is measured on the vertical axis?', 129,
     [('The number of workers willing to work', False),
      ('The wage, the price that workers receive for their labor', True),
      ('The price of the goods that workers produce', False),
      ('The profit firms earn from each worker', False),
      ('The number of unemployed workers', False)]),
    ('labor', 'graph1', G1 + '. With no minimum wage, what are the equilibrium wage and the number of workers '
                             'employed?', 300,
     [('$12 per hour and 3 workers', True), ('$15 per hour and 2 workers', False),
      ('$15 per hour and 4 workers', False), ('$9 per hour and 3 workers', False),
      ('$12 per hour and 6 workers', False)]),
    ('labor', 'graph1', G1 + ' with a minimum wage of $15 per hour. How many workers are hired, and how many workers '
                             'are unemployed?', 433,
     [('2 hired and 2 unemployed', True), ('4 hired and 2 unemployed', False), ('3 hired and 1 unemployed', False),
      ('2 hired and 4 unemployed', False), ('2 hired and 1 unemployed', False)]),
    ('labor', 'graph1', G1 + '. If the government sets a minimum wage of $9 per hour, which of the following is '
                             'true?', 393,
     [('The wage stays at $12 and 3 workers are employed.', True),
      ('The wage falls to $9 and 4 workers are employed.', False),
      ('The wage falls to $9 and 2 workers are employed.', False),
      ('There is a surplus of 2 workers.', False),
      ('There is a shortage of 2 workers.', False)]),
    ('labor', 'graph2', G2 + 'What is the amount of unemployment caused by the minimum wage?', 462,
     [('L1', False), ('L2 − L1', False), ('L3 − L2', False), ('L3 − L1', True), ('L3', False)]),
    ('labor', None, 'The government sets a minimum wage above the equilibrium wage. Which of the following will '
                    'occur?<br><br>'
                    'I. The quantity of labor demanded decreases<br>'
                    'II. The quantity of labor supplied increases<br>'
                    'III. The supply of labor shifts to the right', 433,
     [('I only', False), ('II only', False), ('I and II only', True), ('II and III only', False),
      ('I, II and III', False)]),

    ('win', None, 'The government sets a minimum wage above the equilibrium wage. Which group is definitely made '
                  'worse off?', 491,
     [('Workers who keep their jobs', False), ('Firms that hire workers', True), ('All workers', False),
      ('Consumers of the goods firms produce', False), ('No group, since wages are higher for everyone', False)]),
    ('win', 'graph2', G2 + 'Which area represents consumer surplus, the surplus that firms receive from hiring '
                           'workers?', 620,
     [('W5, D, W3', False), ('W5, A, W4', True), ('W4, A, E, W1', False), ('W4, A, C, W3', False),
      ('A, D, E', False)]),
    ('win', 'graph2', G2 + 'Which area represents producer surplus, the surplus that workers receive?', 586,
     [('W3, D, W1', False), ('W4, A, E, W1', True), ('W4, B, W1', False), ('W4, A, C, W3', False),
      ('W5, A, W4', False)]),
    ('win', 'graph2', G2 + 'Which area represents the deadweight loss caused by the minimum wage?', 650,
     [('A, B, D', False), ('A, D, E', True), ('W4, A, C, W3', False), ('C, D, E', False), ('A, C, D', False)]),
    ('win', 'graph2', G2 + 'What are the marginal benefit and marginal cost of the last worker hired?', 665,
     [('Marginal benefit W3, marginal cost W3', False), ('Marginal benefit W2, marginal cost W4', False),
      ('Marginal benefit W4, marginal cost W2', True), ('Marginal benefit W5, marginal cost W1', False),
      ('Marginal benefit W4, marginal cost W4', False)]),
    ('win', None, 'Which of the following best explains why producer surplus may either increase or decrease when a '
                  'binding minimum wage is set?', 609,
     [('Workers who keep their jobs gain from the higher wage, but workers who can no longer find a job lose their '
       'surplus.', True),
      ('Firms pay a higher wage, but they hire more workers.', False),
      ('The supply of labor may shift either to the left or to the right.', False),
      ('Consumer surplus is transferred to firms.', False),
      ('Deadweight loss may be either positive or negative.', False)]),
    ('win', None, 'The government sets a minimum wage above the equilibrium wage. Which of the following must be '
                  'true?<br><br>'
                  'I. Consumer surplus decreases<br>'
                  'II. Producer surplus increases<br>'
                  'III. Social surplus decreases', 626,
     [('I only', False), ('II only', False), ('I and III only', True), ('II and III only', False),
      ('I, II and III', False)]),
    ('win', None, 'A binding minimum wage is set in a labor market. At the quantity of labor hired, which of the '
                  'following is true?', 665,
     [('Marginal benefit equals marginal cost, so the market is allocatively efficient.', False),
      ('Marginal benefit exceeds marginal cost, so the market is not allocatively efficient.', True),
      ('Marginal cost exceeds marginal benefit, so the market is not allocatively efficient.', False),
      ('Marginal benefit exceeds marginal cost, so the market is allocatively efficient.', False),
      ('Marginal cost exceeds marginal benefit, so the market is allocatively efficient.', False)]),
    ('win', None, 'The minimum wage is $15 per hour. A restaurant owner secretly pays a worker $11 per hour in cash '
                  'and does not report it to the government. This is an example of', 694,
     [('a black market', True), ('a binding price ceiling', False), ('a surplus of labor', False),
      ('allocative efficiency', False), ('a non-binding minimum wage', False)]),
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

    # Fix 1: rename (progress stays with the topic id), add one topic, move three questions
    run("UPDATE question_topic SET name = :new WHERE chapter_id = :c AND name = :old",
        new=TOPICS['labor'], old=OLD_TOPIC, c=chapter_id)
    topics = {key: topic(name) for key, name in TOPICS.items()}

    for dest, pattern in MOVING:
        qids = [r[0] for r in conn.execute(sa.text(
            "SELECT id FROM question WHERE chapter_id = :c AND topic_id = :f AND text LIKE :t"),
            {'c': chapter_id, 'f': topics['labor'], 't': pattern}).all()]
        move(qids, topics['labor'], topics[dest])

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
