"""Chapter 3.4: five new questions, two renamed subtopics, one question cut, one moved, one redrawn

Reviewed and approved in the "Chapter 3.4 Question Review" doc (2026-11-30):
  * "XED - calculation" becomes "Calculating XED"; "XED - interpretation" becomes
    "Complements, Substitutes and Closeness".
  * Cut (Unit 3 plan): the XED-of-zero question, with students' answers and topic progress.
  * Fix 2: the hamburgers and hot dogs question moves to Complements, Substitutes and Closeness, with progress.
  * Fix 3 rejected in review: tablets and smartphones stay as written.
  * Fix 4: the XED table picture becomes a table figure and its stem no longer says "The above table".
  * New: one calculation question and four complements/substitutes/closeness questions (one with a table).

Matched by chapter name, topic name and question text (ids differ between local and live databases);
each step is a no-op once applied.

Revision ID: c3e7a1f5d9b2
Revises: b8d2f6a4c9e1
Create Date: 2026-11-30
"""
import json

from alembic import op
import sqlalchemy as sa

revision = 'c3e7a1f5d9b2'
down_revision = 'b8d2f6a4c9e1'
branch_labels = None
depends_on = None

CHAPTER = '3.4 Cross Price Elasticity of Demand (XED)'
CALC = ('XED - calculation', 'Calculating XED')
REL = ('XED - interpretation', 'Complements, Substitutes and Closeness')

CUT = 'If the cross-price elasticity of demand between good X and good Y is zero, which of the following must be true?'

MOVE = ('The cross price elasticity of demand coefficient for hamburgers and hot dogs is calculated to be 0.5.  '
        'Based on this information, hamburgers and hot dogs are considered to be:')

TABLE_URL = 'https://evtds-seeds.s3.us-east-2.amazonaws.com/XEDTable.png'
TABLE_OLD = ('The above table shows the price of good A and quantity demanded of good B in two different time '
             'periods.  Based upon the table, it can be inferred that good A and good B are')
TABLE_NEW = ('The table shows the price of good A and the quantity demanded of good B in two different months. '
             'Based on the table, it can be inferred that good A and good B are')

FIGURES = {
    'XED_TABLE': {'type': 'table', 'columns': ['Month', 'Price of good A', 'Quantity demanded of good B'],
                  'rows': [['July', '$300', 600], ['August', '$400', 800]]},
    'BREAD': {'type': 'table', 'caption': 'The price of bread rises by 10%',
              'columns': ['Good', 'Percentage change in quantity demanded'],
              'rows': [['Butter', '−15%'], ['Jam', '−2%'], ['Bagels', '+8%']]},
}

# (topic, figure key or None, text, video_start seconds, [(answer, is_correct), ...]) in A-E order
NEW_QUESTIONS = [
    ('calc', None, "The price of a new car rises from $20,000 to $24,000. As a result, a gas station's sales of "
                   'gasoline fall from 2,000 gallons a day to 1,700 gallons a day. Which of the following gives the '
                   'cross-price elasticity of demand between cars and gasoline and the relationship between the two '
                   'goods?', 124,
     [('0.75; substitutes', False), ('-0.75; complements', True), ('-1.33; complements', False),
      ('-0.75; substitutes', False), ('1.33; substitutes', False)]),

    ('rel', None, 'Coca-Cola and Pepsi-Cola are substitute goods. If the price of Coca-Cola falls, which of the '
                  'following describes the change in the quantity demanded of Pepsi-Cola and the sign of the '
                  'cross-price elasticity of demand?', 377,
     [('Quantity demanded of Pepsi-Cola rises, and XED is positive.', False),
      ('Quantity demanded of Pepsi-Cola rises, and XED is negative.', False),
      ('Quantity demanded of Pepsi-Cola falls, and XED is positive.', True),
      ('Quantity demanded of Pepsi-Cola falls, and XED is negative.', False),
      ('Quantity demanded of Pepsi-Cola does not change, and XED is negative.', False)]),
    ('rel', None, 'The cross-price elasticity of demand between good A and each of four other goods is: good B, '
                  '-2.0; good C, -0.1; good D, 0.3; good E, 1.5. Which of the following is true?', 466,
     [('Goods A and B are the most closely related, because the absolute value of their XED is the largest.', True),
      ('Goods A and E are the most closely related, because their XED is the largest number.', False),
      ('Goods A and C are the most closely related, because their XED is closest to zero.', False),
      ('Goods A and B are the least closely related, because their XED is the smallest number.', False),
      ('Goods A and D are the most closely related, because they are substitutes.', False)]),
    ('rel', 'BREAD', 'The price of bread rises by 10 percent. The table shows the resulting percentage change in the '
                     'quantity demanded of three other goods. Which of the following is true?<br><br>I. Bread and '
                     'butter are complements.<br>II. Bread and bagels are substitutes.<br>III. Bread and jam are '
                     'more closely related than bread and butter.', 466,
     [('I only', False), ('II only', False), ('III only', False), ('I and II only', True), ('I, II and III', False)]),
    ('rel', None, 'Which of the following statements about cross-price elasticity of demand is true?<br><br>I. It is '
                  'calculated as the percentage change in quantity demanded of one good divided by the percentage '
                  'change in the price of another good.<br>II. It is negative for substitute goods.<br>III. The '
                  'larger its absolute value, the more closely related the two goods are.', 539,
     [('I only', False), ('II only', False), ('I and II only', False), ('I and III only', True),
      ('I, II and III', False)]),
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

    # Topics
    for old, new in (CALC, REL):
        run("UPDATE question_topic SET name = :new WHERE chapter_id = :c AND name = :old", new=new, old=old, c=chapter_id)
    topics = {'calc': topic(CALC[1]), 'rel': topic(REL[1])}

    # Cut the XED-of-zero question, with answers and progress
    cut = conn.execute(sa.text("SELECT id, topic_id FROM question WHERE chapter_id = :c AND text = :t"),
                       {'c': chapter_id, 't': CUT}).all()
    if cut:
        qids = [r[0] for r in cut]
        for t in {r[1] for r in cut}:
            take_out([r[0] for r in cut if r[1] == t], t)
        run("DELETE FROM user_performance WHERE question_id = ANY(:q)", q=qids)
        run("DELETE FROM answer WHERE question_id = ANY(:q)", q=qids)
        run("DELETE FROM question WHERE id = ANY(:q)", q=qids)

    # Fix 2: move hamburgers and hot dogs
    moving = [r[0] for r in conn.execute(sa.text(
        "SELECT id FROM question WHERE chapter_id = :c AND text = :t AND topic_id = :f"),
        {'c': chapter_id, 't': MOVE, 'f': topics['calc']}).all()]
    move(moving, topics['calc'], topics['rel'])

    # Fix 4: XED table picture becomes a table figure, self-contained stem
    run("UPDATE question SET figure = CAST(:f AS JSON) WHERE chapter_id = :c AND image_url = :u AND figure IS NULL",
        f=json.dumps(FIGURES['XED_TABLE']), c=chapter_id, u=TABLE_URL)
    run("UPDATE question SET text = :n WHERE chapter_id = :c AND text = :o", n=TABLE_NEW, o=TABLE_OLD, c=chapter_id)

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
