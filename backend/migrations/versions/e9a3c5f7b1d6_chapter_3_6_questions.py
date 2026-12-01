"""Chapter 3.6: fourteen new questions, two renamed subtopics, two cuts, two pictures redrawn as figures

Reviewed and approved in the "Chapter 3.6 Question Review" doc (2026-11-30):
  * Fix 1: "PES Calculation" becomes "Calculating and Interpreting PES"; "PES - determinants" becomes
    "Determinants of PES".
  * Fix 2 (Unit 3 plan): cut the rare earth mineral (perfectly inelastic supply) and cold storage questions,
    with students' answers and topic progress.
  * Fix 3: the good Y and good Z pictures become figures; stems drop "above" and give the price range.
  * Fix 4: the car manufacturer spare capacity question rewatches at 9:01 instead of 8:57.
  * New: five calculation questions (one on a supply graph) and nine determinants questions.

Matched by chapter name, topic name and question text (ids differ between local and live databases);
each step is a no-op once applied.

Revision ID: e9a3c5f7b1d6
Revises: d5f9b3c7a1e4
Create Date: 2026-11-30
"""
import json

from alembic import op
import sqlalchemy as sa

revision = 'e9a3c5f7b1d6'
down_revision = 'd5f9b3c7a1e4'
branch_labels = None
depends_on = None

CHAPTER = '3.6 Price Elasticity of Supply'
CALC = ('PES Calculation', 'Calculating and Interpreting PES')
DET = ('PES - determinants', 'Determinants of PES')

CUTS = [
    'The above diagram shows the supply curve for a rare earth mineral.  Which of the following is true?',
    'A company producing seasonal fruit can store surplus in cold storage. How does the ability to store inventory '
    'influence the price elasticity of supply?',
]

SPARE = ('If a car manufacturer has significant spare production capacity, what impact will this have on the price '
         'elasticity of supply?')
SPARE_OLD_START, SPARE_NEW_START = 537, 541


def supply_graph(alt, x_label, x_max, y_label, y_max, line, label_at, p1, p2, x_ticks, y_ticks):
    return {'type': 'graph', 'alt': alt,
            'x': {'label': x_label, 'max': x_max}, 'y': {'label': y_label, 'max': y_max}, 'origin': '0',
            'curves': [{'label': 'Supply', 'points': line, 'color': 'supply', 'labelAt': label_at}],
            'guides': [[[0, p1[1]], p1], [p1, [p1[0], 0]], [[0, p2[1]], p2], [p2, [p2[0], 0]]],
            'xTicks': x_ticks, 'yTicks': y_ticks,
            'points': [{'at': p1, 'dot': True}, {'at': p2, 'dot': True}]}


FIGURES = {
    'GOOD_Y': supply_graph('An upward-sloping supply curve for good Y. At a price of $1 the quantity supplied is 100; '
                           'at a price of $2 the quantity supplied is 400.',
                           'Quantity', 550, 'Price', 3.5, [[20, 0.733], [500, 2.333]], [470, 2.7],
                           [100, 1], [400, 2],
                           [[100, '100'], [200, '200'], [300, '300'], [400, '400'], [500, '500']],
                           [[1, '$1'], [2, '$2'], [3, '$3']]),
    'GOOD_Z': supply_graph('An upward-sloping supply curve for good Z. At a price of $1 the quantity supplied is 100; '
                           'at a price of $3 the quantity supplied is 200.',
                           'Quantity', 350, 'Price', 3.7, [[60, 0.2], [220, 3.4]], [240, 3.1],
                           [100, 1], [200, 3],
                           [[100, '100'], [200, '200'], [300, '300']],
                           [[1, '$1'], [2, '$2'], [3, '$3']]),
    'TOMATOES': supply_graph('An upward-sloping supply curve for tomatoes. At a price of $4 per pound the quantity '
                             'supplied is 50 tons; at a price of $5 per pound the quantity supplied is 80 tons.',
                             'Quantity\n(tons per week)', 120, 'Price\n(per pound)', 7, [[0, 2.333], [110, 6]],
                             [100, 6.3], [50, 4], [80, 5],
                             [[50, '50'], [80, '80']], [[4, '$4'], [5, '$5']]),
}

# (image_url, figure key, old text, new text)
PICTURES = [
    ('https://evtds-seeds.s3.us-east-2.amazonaws.com/ElasticSupplyCurveNumbers.png', 'GOOD_Y',
     'The above diagram shows the supply curve for good Y.  According to the diagram, supply for good Y is',
     'The diagram shows the supply curve for good Y. When the price rises from $1 to $2, supply for good Y over '
     'this price range is'),
    ('https://evtds-seeds.s3.us-east-2.amazonaws.com/Inelastic+supply.png', 'GOOD_Z',
     'The above diagram shows the supply curve for good Z.  According to the diagram, supply for good Z is',
     'The diagram shows the supply curve for good Z. When the price rises from $1 to $3, supply for good Z over '
     'this price range is'),
]

# (topic, figure key or None, text, video_start seconds, [(answer, is_correct), ...]) in A-E order
NEW_QUESTIONS = [
    ('calc', None, 'When the price of lumber rises from $200 to $250 per thousand board feet, the quantity of lumber '
                   'supplied rises from 1,000 to 1,150 thousand board feet per week. Which of the following gives the '
                   'price elasticity of supply of lumber and describes supply over this price range?', 321,
     [('0.6; supply is inelastic', True), ('0.6; supply is elastic', False), ('1.67; supply is elastic', False),
      ('1.67; supply is inelastic', False), ('0.15; supply is inelastic', False)]),
    ('calc', None, 'The price elasticity of supply of wheat is 1.5. If the price of wheat falls by 10 percent, what is '
                   'the expected change in the quantity of wheat supplied?', 218,
     [('Quantity supplied will decrease by 15%', True), ('Quantity supplied will increase by 15%', False),
      ('Quantity supplied will decrease by 6.7%', False), ('Quantity supplied will decrease by 1.5%', False),
      ('Quantity supplied will increase by 6.7%', False)]),
    ('calc', None, 'Which of the following statements about the price elasticity of supply is true?<br><br>I. It is '
                   'calculated as the percentage change in quantity supplied divided by the percentage change in '
                   'price.<br>II. It is always positive because of the law of supply.<br>III. If it is 0.4, a 10 '
                   'percent increase in price leads to a 25 percent increase in quantity supplied.', 276,
     [('I only', False), ('II only', False), ('I and II only', True), ('II and III only', False),
      ('I, II and III', False)]),
    ('calc', 'TOMATOES', 'The graph shows the supply curve for tomatoes. When the price of tomatoes rises from $4 to '
                         '$5 per pound, which of the following gives the price elasticity of supply and describes '
                         'supply over this price range?', 159,
     [('2.4; supply is elastic', True), ('2.4; supply is inelastic', False), ('0.42; supply is inelastic', False),
      ('0.42; supply is elastic', False), ('1.9; supply is elastic', False)]),
    ('calc', None, 'The price elasticity of supply of bicycles is 0.5. If the quantity of bicycles supplied rose by 8 '
                   'percent, which of the following describes the change in the price of bicycles?', 139,
     [('Price rose by 4%', False), ('Price rose by 8%', False), ('Price rose by 16%', True),
      ('Price fell by 16%', False), ('Price fell by 4%', False)]),

    ('det', None, 'Which of the following industries is most likely to have the most elastic supply?', 433,
     [('A pharmaceutical company whose drug can be made only by a few highly trained chemists', False),
      ('A pizza delivery business that uses low-skill workers and ordinary ovens', True),
      ('A violin maker whose instruments are built by hand by two master craftspeople', False),
      ('A jet engine manufacturer that uses machinery built only for its own products', False),
      ('A nuclear power plant that needs specially licensed engineers', False)]),
    ('det', None, 'Which of the following best explains why the supply of a specialized medicine is likely to be more '
                  'inelastic than the supply of fast-food meals?', 477,
     [('Consumers buy fast-food meals more often than medicine.', False),
      ('The price of medicine is higher than the price of fast-food meals.', False),
      ('The workers and equipment needed to make the medicine are specialized and hard to obtain quickly.', True),
      ('The demand for medicine is more inelastic than the demand for fast-food meals.', False),
      ('Fast-food restaurants have no spare capacity.', False)]),
    ('det', None, 'If workers and equipment can easily be moved into the production of a good, the price elasticity '
                  'of supply of that good is most likely to be', 524,
     [('elastic, because producers can quickly increase output when the price rises', True),
      ('inelastic, because producers can quickly increase output when the price rises', False),
      ('elastic, because consumers can easily switch to other goods', False),
      ('inelastic, because producers face higher costs', False),
      ('negative, because more producers enter the market', False)]),
    ('det', None, 'Bakery A runs its ovens 24 hours a day and cannot bake any more bread. Bakery B uses its ovens only '
                  'half of each day. If the price of bread rises, which of the following is most likely true?', 541,
     [("Bakery A's supply is more elastic, because it already produces more bread.", False),
      ("Bakery B's supply is more elastic, because it has spare capacity.", True),
      ("Bakery B's supply is more inelastic, because its ovens sit unused.", False),
      ('Both bakeries have the same price elasticity of supply, because they sell the same good.', False),
      ('Neither bakery will increase quantity supplied, because the price of bread does not affect bakeries.',
       False)]),
    ('det', None, 'In the context of the price elasticity of supply, spare capacity refers to', 559,
     [('the extra goods a firm keeps in storage', False),
      ('the amount by which quantity demanded exceeds quantity supplied', False),
      ('factors of production available to a firm that are not being used to their full capacity', True),
      ('the maximum amount a firm can produce', False),
      ('the workers a firm has laid off', False)]),
    ('det', None, "A steel mill is operating at full capacity. If the price of steel increases, the mill's price "
                  'elasticity of supply is most likely to be', 586,
     [('elastic, because the higher price gives the mill an incentive to produce more', False),
      ('elastic, because the mill already produces a large quantity of steel', False),
      ('inelastic, because the mill has little room to increase output', True),
      ('inelastic, because the higher price reduces the quantity of steel demanded', False),
      ('negative, because the mill cannot increase output', False)]),
    ('det', None, 'One month after the price of avocados rose, economists estimated the price elasticity of supply of '
                  'avocados at 0.3. Three years later, they estimated it at 1.4. Which of the following best explains '
                  'the difference?', 630,
     [("Avocado producers' costs fell over the three years.", False),
      ('Consumers found substitutes for avocados over the three years.', False),
      ('Over time, producers realized prices were higher and shifted more factors of production into growing '
       'avocados.', True),
      ('Supply becomes more inelastic the longer the time period considered.', False),
      ('The law of supply holds only in the long run.', False)]),
    ('det', None, 'The price of lumber rises sharply and stays high. Which of the following is true?<br><br>I. '
                  'Quantity supplied of lumber will rise by a relatively small percentage in the week after the price '
                  'increase.<br>II. Supply of lumber will be more elastic five years after the price increase than one '
                  'week after it.<br>III. The price elasticity of supply of lumber will become negative in the long '
                  'run.', 630,
     [('I only', False), ('II only', False), ('I and II only', True), ('II and III only', False),
      ('I, II and III', False)]),
    ('det', None, 'Firm X hires low-skill workers and has unused equipment. Firm Y relies on specialized workers and is '
                  "already operating at full capacity. If the price of each firm's product rises by 20 percent, which "
                  'of the following is most likely?', 422,
     [('Quantity supplied rises by more than 20% at both firms.', False),
      ('Quantity supplied rises by less than 20% at both firms.', False),
      ('Quantity supplied rises by more than 20% at Firm X and by less than 20% at Firm Y.', True),
      ('Quantity supplied rises by less than 20% at Firm X and by more than 20% at Firm Y.', False),
      ('Quantity supplied falls at Firm Y because it cannot hire more workers.', False)]),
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

    # Fix 1: rename topics (progress stays with the topic ids)
    for old, new in (CALC, DET):
        run("UPDATE question_topic SET name = :new WHERE chapter_id = :c AND name = :old", new=new, old=old, c=chapter_id)
    topics = {'calc': topic(CALC[1]), 'det': topic(DET[1])}

    # Fix 2: cut two questions, with answers and progress
    cut = conn.execute(sa.text("SELECT id, topic_id FROM question WHERE chapter_id = :c AND text = ANY(:t)"),
                       {'c': chapter_id, 't': CUTS}).all()
    if cut:
        qids = [r[0] for r in cut]
        for t in {r[1] for r in cut}:
            take_out([r[0] for r in cut if r[1] == t], t)
        run("DELETE FROM user_performance WHERE question_id = ANY(:q)", q=qids)
        run("DELETE FROM answer WHERE question_id = ANY(:q)", q=qids)
        run("DELETE FROM question WHERE id = ANY(:q)", q=qids)

    # Fix 3: pictures become figures, self-contained stems
    for url, fig, old, new in PICTURES:
        run("UPDATE question SET figure = CAST(:f AS JSON) WHERE chapter_id = :c AND image_url = :u AND figure IS NULL",
            f=json.dumps(FIGURES[fig]), c=chapter_id, u=url)
        run("UPDATE question SET text = :n WHERE chapter_id = :c AND text = :o", n=new, o=old, c=chapter_id)

    # Fix 4: rewatch time
    run("UPDATE question SET video_start = :new WHERE chapter_id = :c AND text = :t AND video_start = :old",
        new=SPARE_NEW_START, old=SPARE_OLD_START, c=chapter_id, t=SPARE)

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
