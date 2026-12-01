"""Chapter 3.5: nine new questions, two renamed subtopics, one reworded stem, three new rewatch times

Reviewed and approved in the "Chapter 3.5 Question Review" doc (2026-11-30):
  * Fix 1: "YED - calculation" becomes "Calculating YED"; "YED - interpretation" becomes
    "Normal, Inferior, Luxury and Necessity Goods".
  * Fix 2: the yellow wigs stem says "quantity demanded" instead of "demand"; a trailing space is
    removed from its first answer.
  * Fix 3: bus tickets and designer handbags rewatch at 2:00; Bella's high-speed WiFi at 9:03.
  * New: four calculation questions and five classification questions (one with a table).

Matched by chapter name, topic name and question text (ids differ between local and live databases);
each step is a no-op once applied.

Revision ID: d5f9b3c7a1e4
Revises: c3e7a1f5d9b2
Create Date: 2026-11-30
"""
import json

from alembic import op
import sqlalchemy as sa

revision = 'd5f9b3c7a1e4'
down_revision = 'c3e7a1f5d9b2'
branch_labels = None
depends_on = None

CHAPTER = '3.5 Income Elasticity of Demand'
CALC = ('YED - calculation', 'Calculating YED')
TYPES = ('YED - interpretation', 'Normal, Inferior, Luxury and Necessity Goods')

WIGS_OLD = ('When consumer incomes fell by 40%, demand for yellow wigs rose by 30%.  '
            'Based upon this information, which of the following is correct?')
WIGS_NEW = ('When consumer incomes fell by 40%, quantity demanded of yellow wigs rose by 30%.  '
            'Based upon this information, which of the following is correct?')
WIGS_ANSWER = ('Yellow wigs are normal goods and Income Elasticity of Demand (YED)=0.75 ',
               'Yellow wigs are normal goods and Income Elasticity of Demand (YED)=0.75')

REWATCH = [
    ('Income elasticity of demand for bus tickets is 0.4.  If incomes rise by 20%, what is the expected impact on '
     'quantity demanded of bus tickets?', 120),
    ('Designer handbags have an income elasticity of demand of 2. If incomes increase by 25%, what is the expected '
     'change in quantity demanded for designer handbags?', 120),
    ('For Bella, high speed WiFi is a luxury good. Which of the following could be the value of Bella’s income '
     'elasticity of demand coefficient?', 543),
]

FIGURES = {
    'GOODS': {'type': 'table', 'caption': 'Consumer incomes rise by 10%',
              'columns': ['Good', 'Percentage change in quantity demanded'],
              'rows': [['Toothpaste', '+4%'], ['Silly hats', '+25%'], ['Microwavable dinners', '−6%']]},
}

# (topic, figure key or None, text, video_start seconds, [(answer, is_correct), ...]) in A-E order
NEW_QUESTIONS = [
    ('calc', None, "Kai's weekly income rises from $500 to $750. As a result, the number of restaurant meals Kai buys "
                   "each month rises from 4 to 8. Which of the following gives Kai's income elasticity of demand for "
                   'restaurant meals and the type of good restaurant meals are for Kai?', 86,
     [('0.5; a necessity', False), ('0.5; a luxury', False), ('2.0; a luxury', True), ('2.0; a necessity', False),
      ('2.0; an inferior good', False)]),
    ('calc', None, "When Sam's monthly income rises from $2,000 to $2,500, the number of packs of instant noodles Sam "
                   "buys each month falls from 20 to 18. Which of the following gives Sam's income elasticity of "
                   'demand for instant noodles and the type of good instant noodles are for Sam?', 324,
     [('-2.5; an inferior good', False), ('-0.4; an inferior good', True), ('-0.4; a necessity', False),
      ('-0.4; a normal good', False), ('-2.5; a luxury', False)]),
    ('calc', None, 'The income elasticity of demand for jeans is 0.5. If the quantity demanded of jeans rose by 6 '
                   'percent, which of the following describes the change in consumer incomes?', 120,
     [('Incomes rose by 3%', False), ('Incomes rose by 6%', False), ('Incomes rose by 12%', True),
      ('Incomes fell by 12%', False), ('Incomes fell by 3%', False)]),
    ('calc', None, 'The income elasticity of demand for secondhand clothing is -1.5. If consumer incomes fall by 10 '
                   'percent, what is the expected change in the quantity demanded of secondhand clothing?', 396,
     [('Quantity demanded will fall by 15%', False), ('Quantity demanded will rise by 15%', True),
      ('Quantity demanded will rise by 1.5%', False), ('Quantity demanded will fall by 1.5%', False),
      ('Quantity demanded will rise by 6.7%', False)]),

    ('types', 'GOODS', 'Consumer incomes rise by 10 percent. The table shows the resulting percentage change in the '
                       'quantity demanded of three goods. Which of the following is true?<br><br>I. Toothpaste is a '
                       'necessity.<br>II. Silly hats are a luxury good.<br>III. Microwavable dinners are a necessity, '
                       'because their income elasticity of demand is less than 1.', 412,
     [('I only', False), ('I and II only', True), ('I and III only', False), ('II and III only', False),
      ('I, II and III', False)]),
    ('types', None, "Ana's income elasticity of demand for high-speed internet is 0.6. Ben's income elasticity of "
                    'demand for high-speed internet is 1.8. Which of the following is true?', 543,
     [('High-speed internet is a luxury good for both, because it is expensive.', False),
      ('High-speed internet is a necessity for both, because most people need it.', False),
      ('High-speed internet is a necessity for Ana and a luxury good for Ben.', True),
      ('High-speed internet is a luxury good for Ana and a necessity for Ben.', False),
      ('High-speed internet is an inferior good for Ana and a normal good for Ben.', False)]),
    ('types', None, 'Automobiles are a normal good. If consumer incomes fall, which of the following describes the '
                    'change in the quantity demanded of automobiles and the sign of the income elasticity of '
                    'demand?', 208,
     [('Quantity demanded of automobiles rises, and YED is positive.', False),
      ('Quantity demanded of automobiles rises, and YED is negative.', False),
      ('Quantity demanded of automobiles falls, and YED is negative.', False),
      ('Quantity demanded of automobiles falls, and YED is positive.', True),
      ('Quantity demanded of automobiles does not change, and YED is positive.', False)]),
    ('types', None, 'Which of the following statements about income elasticity of demand is true?<br><br>I. It is '
                    'calculated as the percentage change in quantity demanded of a good divided by the percentage '
                    'change in income.<br>II. A necessity has an income elasticity of demand between 0 and 1.<br>'
                    'III. An inferior good has an income elasticity of demand greater than 1.', 482,
     [('I only', False), ('III only', False), ('I and II only', True), ('II and III only', False),
      ('I, II and III', False)]),
    ('types', None, "When Maria's income rises, she buys more toothpaste, but her quantity demanded of toothpaste "
                    'rises by a smaller percentage than her income. For Maria, toothpaste is', 482,
     [('an inferior good', False), ('a normal good and a necessity', True), ('a normal good and a luxury good', False),
      ('an inferior good and a necessity', False),
      ('a luxury good, because its income elasticity of demand is greater than 1', False)]),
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

    # Fix 1: rename topics (progress stays with the topic ids)
    for old, new in (CALC, TYPES):
        run("UPDATE question_topic SET name = :new WHERE chapter_id = :c AND name = :old", new=new, old=old, c=chapter_id)
    topics = {'calc': topic(CALC[1]), 'types': topic(TYPES[1])}

    # Fix 2: yellow wigs wording
    run("UPDATE question SET text = :n WHERE chapter_id = :c AND text = :o", n=WIGS_NEW, o=WIGS_OLD, c=chapter_id)
    run("UPDATE answer SET text = :n WHERE text = :o AND question_id IN "
        "(SELECT id FROM question WHERE chapter_id = :c AND text = :q)",
        n=WIGS_ANSWER[1], o=WIGS_ANSWER[0], c=chapter_id, q=WIGS_NEW)

    # Fix 3: rewatch times
    for text, start in REWATCH:
        run("UPDATE question SET video_start = :v WHERE chapter_id = :c AND text = :t", v=start, c=chapter_id, t=text)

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
