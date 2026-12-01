"""Chapter 6.1: eighteen new questions, three subtopics, two new graphs

Reviewed and approved in the "Chapter 6.1 Question Review" doc (2026-11-30):
  * "The Short Run Production Function" -> "Short Run, Total, Average and Marginal Product" (keeps the short run,
    MP formula and bakery questions); new topics "Marginal Product and Diminishing Returns" (law of diminishing
    marginal returns, MP positive but falling, TP at its maximum) and "Marginal Product and Average Product"
    (MP above AP, MP crosses AP), with their progress.
  * No cuts, no fixes.
  * New: five on short run / TP / AP / MP, seven on diminishing returns and MP vs TP, six on MP vs AP.
  * Two new figures: Graph 1 (total product curve, A at L1, B at its peak at L2) and Graph 2 (MP and AP curves,
    MP peaks at L1, crosses AP's peak at L2, reaches zero at L3), plus four tables.

Matched by chapter name, topic name and question text (ids differ between local and live databases);
each step is a no-op once applied.

Revision ID: b4f8d2a6e1c9
Revises: a8e4c2f6d3b7
Create Date: 2026-11-30
"""
import json

from alembic import op
import sqlalchemy as sa

revision = 'b4f8d2a6e1c9'
down_revision = 'a8e4c2f6d3b7'
branch_labels = None
depends_on = None

CHAPTER = '6.1 The Short Run Production Function'
OLD_TOPIC = 'The Short Run Production Function'
TOPICS = {
    'calc': 'Short Run, Total, Average and Marginal Product',
    'dim': 'Marginal Product and Diminishing Returns',
    'ap': 'Marginal Product and Average Product',
}

MOVING = [
    ('dim', 'The law of diminishing marginal returns states that'),
    ('dim', 'When marginal product is positive but falling, total product is'),
    ('dim', 'Total product is at its maximum when marginal product is'),
    ('ap', 'If the marginal product of the next worker is greater than the current average product, then hiring '
           'that worker will cause average product to'),
    ('ap', 'The marginal product curve intersects the average product curve'),
]


def dot(at, label, pos):
    return {'at': at, 'label': label, 'pos': pos, 'dot': True, 'color': 'black'}


def sample(f, stop):
    return [[round(x, 3), round(f(x), 3)] for x in (i * 0.25 for i in range(int(stop / 0.25) + 1))]


def workers_table(caption, unit, rows):
    return {'type': 'table', 'caption': caption, 'columns': ['Number of workers', f'Total product ({unit})'],
            'rows': [[str(w), str(tp)] for w, tp in rows]}


FIGURES = {
    'tp': {
        'type': 'graph',
        'alt': "A firm's short-run total product curve. Total product rises at an increasing rate from zero up to L1 "
               "(point A), rises at a decreasing rate from L1 to its peak at L2 (point B), and falls beyond L2.",
        'x': {'label': 'Quantity of labor', 'max': 10.6}, 'y': {'label': 'Total product', 'max': 72}, 'origin': '0',
        'curves': [{'label': 'TP', 'points': sample(lambda x: 3 * x * x - 0.25 * x ** 3, 10), 'color': 'supply',
                    'labelAt': [10.1, 45]}],
        'guides': [[[4, 32], [4, 0]], [[8, 64], [8, 0]]],
        'xTicks': [[4, 'L1'], [8, 'L2']], 'yTicks': [],
        'points': [dot([4, 32], 'A', 'nw'), dot([8, 64], 'B', 'n')],
    },
    'mpap': {
        'type': 'graph',
        'alt': "A firm's short-run marginal product (MP) and average product (AP) curves. MP rises to its peak at L1, "
               "then falls, crossing AP at AP's peak at L2, and reaches zero at L3. AP rises up to L2 and falls "
               "after it.",
        'x': {'label': 'Quantity of labor', 'max': 10}, 'y': {'label': 'Output per worker', 'max': 14},
        'origin': '0',
        'curves': [{'label': 'MP', 'points': sample(lambda x: 6 * x - 0.75 * x * x, 8), 'color': 'green',
                    'labelAt': [7.6, 2.6]},
                   {'label': 'AP', 'points': sample(lambda x: 3 * x - 0.25 * x * x, 9.5), 'color': 'purple',
                    'labelAt': [9.6, 6.6]}],
        'guides': [[[4, 12], [4, 0]], [[6, 9], [6, 0]]],
        'xTicks': [[4, 'L1'], [6, 'L2'], [8, 'L3']], 'yTicks': [],
    },
    'pizza': workers_table('Pizza shop', 'pizzas per hour', [(0, 0), (1, 12), (2, 30), (3, 45), (4, 56), (5, 60)]),
    'dim': workers_table('Short-run production', 'units per day',
                         [(0, 0), (1, 8), (2, 20), (3, 35), (4, 45), (5, 50), (6, 50)]),
    'neg': workers_table('Short-run production', 'units per day',
                         [(0, 0), (1, 5), (2, 12), (3, 18), (4, 22), (5, 22), (6, 20)]),
    'avg': workers_table('Short-run production', 'units per day', [(1, 10), (2, 24), (3, 39), (4, 52), (5, 60)]),
}

PIZZA = "The table shows a pizza shop's total product as it hires more workers. "
TABLE = "The table shows a firm's total product as it hires more workers. "
TP = "The graph shows a firm's short-run total product curve. "
MPAP = "The graph shows a firm's short-run marginal product (MP) and average product (AP) curves. "
ROMAN = [('I only', False), ('II only', False), ('III only', False), ('I and II only', True)]

# (topic, figure, text, video_start seconds, [(answer, is_correct), ...]) in A-E order
NEW_QUESTIONS = [
    ('calc', 'pizza', PIZZA + 'What is the marginal product of the 3rd worker?', 210,
     [('12', False), ('15', True), ('18', False), ('30', False), ('45', False)]),
    ('calc', 'pizza', PIZZA + 'What is the average product of labor when the shop employs 4 workers?', 190,
     [('11', False), ('12', False), ('14', True), ('15', False), ('56', False)]),
    ('calc', None, 'Which of the following is true of the long run?', 131,
     [('At least one factor of production is fixed.', False), ('All factors of production are variable.', True),
      ('Capital is fixed and labor is variable.', False), ('Total product cannot change.', False),
      ('Marginal product always rises.', False)]),
    ('calc', None, 'In the short run, a restaurant that wants to increase its output must', 100,
     [('build a larger kitchen', False), ('buy more grills', False),
      ('hire more workers, since labor is the variable input', True), ('raise the price of its meals', False),
      ('increase all of its inputs by the same proportion', False)]),
    ('calc', None, 'A firm employs 5 workers, and the average product of labor is 8 units. If hiring a 6th worker '
                   'raises total product to 46 units, what is the marginal product of the 6th worker?', 190,
     [('6', True), ('7.7', False), ('8', False), ('40', False), ('46', False)]),

    ('dim', None, 'As a firm with a fixed amount of capital hires its first few workers, marginal product often rises. '
                  'Which of the following best explains this?', 582,
     [('Workers hired later are more skilled than workers hired earlier.', False),
      ('Workers can specialize and cooperate with one another.', True),
      ('The firm adds more capital with each worker.', False),
      ('The law of diminishing marginal returns.', False), ('Average product is falling.', False)]),
    ('dim', None, 'In the short run, diminishing marginal returns occur because', 653,
     [('workers hired later are less skilled than earlier workers', False),
      ('a fixed amount of capital is shared among more and more workers', True),
      ('wages rise as more workers are hired', False), ('all factors of production are variable', False),
      ('workers become more specialized', False)]),
    ('dim', 'dim', TABLE + 'Diminishing marginal returns begin with the hiring of which worker?', 635,
     [('The 1st worker', False), ('The 2nd worker', False), ('The 3rd worker', False), ('The 4th worker', True),
      ('The 6th worker', False)]),
    ('dim', 'tp', TP + 'As the firm increases labor from 0 to L1, the marginal product of labor is', 742,
     [('negative and decreasing', False), ('zero', False), ('positive and increasing', True),
      ('positive and decreasing', False), ('negative and increasing', False)]),
    ('dim', 'tp', TP + 'Which of the following is true at point B?<br><br>'
                       'I. Marginal product is zero.<br>'
                       'II. Total product is at its maximum.<br>'
                       'III. Average product is at its maximum.', 762,
     ROMAN + [('I, II and III', False)]),
    ('dim', None, 'If the marginal product of an additional worker is negative, hiring that worker will cause total '
                  'product to', 781,
     [('rise at an increasing rate', False), ('rise at a decreasing rate', False), ('stay the same', False),
      ('fall', True), ('fall to zero', False)]),
    ('dim', 'neg', TABLE + 'Which of the following is true?<br><br>'
                           'I. The marginal product of the 5th worker is zero.<br>'
                           'II. The marginal product of the 6th worker is negative.<br>'
                           'III. Diminishing marginal returns begin with the 4th worker.', 762,
     ROMAN + [('I, II and III', False)]),

    ('ap', None, 'A firm employs 5 workers, and the average product of labor is 20 units. If the 6th worker has a '
                 'marginal product of 14 units, hiring the 6th worker will cause average product to', 926,
     [('rise', False), ('fall', True), ('stay the same', False), ('become negative', False), ('equal 14', False)]),
    ('ap', None, 'Which of the following is true when marginal product is greater than average product?', 857,
     [('Average product is falling.', False), ('Average product is rising.', True),
      ('Total product is falling.', False), ('Marginal product is negative.', False),
      ('Average product is at its maximum.', False)]),
    ('ap', 'mpap', MPAP + 'Average product is at its maximum at which quantity of labor?', 971,
     [('L1', False), ('L2', True), ('L3', False), ('Between L1 and L2', False), ('Between L2 and L3', False)]),
    ('ap', 'mpap', MPAP + 'As the firm increases labor from L1 to L2, which of the following is true?', 857,
     [('Marginal product and average product are both rising.', False),
      ('Marginal product is falling and average product is rising.', True),
      ('Marginal product and average product are both falling.', False),
      ('Marginal product is rising and average product is falling.', False),
      ('Marginal product is negative and average product is falling.', False)]),
    ('ap', 'mpap', MPAP + 'Which of the following is true as the firm increases labor from L2 to L3?<br><br>'
                          'I. Marginal product is positive.<br>'
                          'II. Average product is falling.<br>'
                          'III. Total product is falling.', 926,
     ROMAN + [('II and III only', False)]),
    ('ap', 'avg', TABLE + 'Average product begins to fall when the firm hires which worker?', 913,
     [('The 2nd worker', False), ('The 3rd worker', False), ('The 4th worker', False), ('The 5th worker', True),
      ('Average product never falls.', False)]),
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
        new=TOPICS['calc'], old=OLD_TOPIC, c=chapter_id)
    topics = {key: topic(name) for key, name in TOPICS.items()}

    # Move five questions to the new topics
    for dest, text in MOVING:
        qids = ids("SELECT id FROM question WHERE chapter_id = :c AND topic_id = :f AND text = :t",
                   c=chapter_id, f=topics['calc'], t=text)
        move(qids, topics['calc'], topics[dest])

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
