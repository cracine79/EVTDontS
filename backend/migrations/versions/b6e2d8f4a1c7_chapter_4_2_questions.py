"""Chapter 4.2: eleven new questions, a third subtopic, four pictures redrawn as figures, wording fixes

Reviewed and approved in the "Chapter 4.2 Question Review" doc (2026-11-30):
  * Fix 1: "Subsidies = Impact on price and quantity" -> "Subsidy Effects on Supply, Price and Quantity";
    "Subsidies = Impact on Stakeholders" -> "Surplus, Deadweight Loss and Efficiency" (keeps its five surplus
    questions); its producer revenue, government cost and consumer expenditure questions move to a new topic,
    "Consumers, Producers and Government", taking their progress with them.
  * Fix 2: the four subsidy pictures become figures with the same labels (dots on i, j, k, m, n);
    stems drop "above".
  * Fix 3: "impose(s) a subsidy" -> "grant(s) a subsidy"; a trailing space comes off one answer.
  * New: three on supply/price/quantity, five on consumers/producers/government, three on surplus/efficiency.

Matched by chapter name, topic name, image_url and question text (ids differ between local and live databases);
each step is a no-op once applied.

Revision ID: b6e2d8f4a1c7
Revises: a7d3f9b2c5e8
Create Date: 2026-11-30
"""
import json

from alembic import op
import sqlalchemy as sa

revision = 'b6e2d8f4a1c7'
down_revision = 'a7d3f9b2c5e8'
branch_labels = None
depends_on = None

CHAPTER = '4.2 Subsidies'
RENAMES = {
    'pq': ('Subsidies = Impact on price and quantity', 'Subsidy Effects on Supply, Price and Quantity'),
    'surplus': ('Subsidies = Impact on Stakeholders', 'Surplus, Deadweight Loss and Efficiency'),
}
CPG = 'Consumers, Producers and Government'

# Fix 1: questions moving from the surplus topic to CPG (stem endings, before or after the "above" fix)
MOVING = ['%What is the total revenue to producers after imposition of the subsidy?',
          '%What is the cost of financing the subsidy to government?',
          '%What is the total change to consumer expenditure as a result of the subsidy?']

S3 = 'https://evtds-seeds.s3.us-east-2.amazonaws.com/'


def dot(at, label, pos):
    return {'at': at, 'label': label, 'pos': pos, 'dot': True, 'color': 'black'}


AXES = {'x': {'label': 'Quantity', 'max': 100}, 'y': {'label': 'Price', 'max': 100}}
SUB_CURVES = [{'label': 'Demand', 'points': [[0, 88], [84, 4]], 'color': 'demand'},
              {'label': 'Supply', 'points': [[0, 25], [80, 65]], 'color': 'supply'},
              {'label': 'Supply − Subsidy', 'points': [[0, 8.5], [80, 48.5]], 'color': 'supply', 'labelAt': [66, 33]}]
SUB_GUIDES = [[[0, 51.5], [53, 51.5]], [[0, 46], [42, 46]], [[0, 35], [53, 35]], [[42, 0], [42, 46]],
              [[53, 0], [53, 51.5]]]

FIGURES = {
    'Subsidy1.png': {
        'type': 'graph', **AXES,
        'alt': 'Demand, Supply, and Supply − Subsidy. Before the subsidy, equilibrium is at $18 and quantity 100. '
               'After the subsidy, equilibrium is at $15 and quantity 135; Supply is at $19 at quantity 135.',
        'curves': SUB_CURVES, 'guides': SUB_GUIDES,
        'yTicks': [[51.5, '$19'], [46, '$18'], [35, '$15']], 'xTicks': [[42, '100'], [53, '135']],
    },
    'ABCsubsidyCAPS.png': {
        'type': 'graph', **AXES,
        'alt': 'Demand, Supply, and Supply − Subsidy. Before the subsidy, equilibrium is at $B and quantity D. '
               'After the subsidy, equilibrium is at $C and quantity E; Supply is at $A at quantity E.',
        'curves': SUB_CURVES, 'guides': SUB_GUIDES,
        'yTicks': [[51.5, '$A'], [46, '$B'], [35, '$C']], 'xTicks': [[42, 'D'], [53, 'E']],
    },
    'subswithn.png': {
        'type': 'graph', **AXES,
        'alt': 'Demand starts at a, Supply at e and Supply − Subsidy at f. Before the subsidy, equilibrium is j at '
               'price c and quantity g. After the subsidy, equilibrium is k at price d and quantity h; Supply is at '
               'i (price b) at quantity h, at m at price d, and Supply − Subsidy is at n at quantity g.',
        'curves': [{'label': 'Demand', 'points': [[0, 88], [84, 4]], 'color': 'demand'},
                   {'label': 'Supply', 'points': [[0, 25.3], [65, 83.8]], 'color': 'supply'},
                   {'label': 'Supply − Subsidy', 'points': [[0, 6.3], [80, 78.3]], 'color': 'supply',
                    'labelAt': [62, 52]}],
        'guides': [[[0, 64], [43, 64]], [[0, 55], [33, 55]], [[0, 45], [43, 45]], [[33, 0], [33, 55]],
                   [[43, 0], [43, 64]]],
        'yTicks': [[88, 'a'], [64, 'b'], [55, 'c'], [45, 'd'], [25.3, 'e'], [6.3, 'f']],
        'xTicks': [[33, 'g'], [43, 'h']], 'origin': '0',
        'points': [dot([43, 64], 'i', 'se'), dot([33, 55], 'j', 'e'), dot([43, 45], 'k', 'e'),
                   dot([21.9, 45], 'm', 's'), dot([33, 36], 'n', 'se')],
    },
    'subswithnumbs.png': {
        'type': 'graph',
        'x': {'label': 'Quantity', 'max': 14}, 'y': {'label': 'Price', 'max': 80},
        'alt': 'Demand starts at $75, Supply at $30 and Supply − Subsidy at $15. Before the subsidy, equilibrium is '
               '$45 and quantity 6. After the subsidy, consumers pay $35 for quantity 8, and Supply is at $50 at '
               'quantity 8.',
        'curves': [{'label': 'Demand', 'points': [[0, 75], [12.5, 12.5]], 'color': 'demand'},
                   {'label': 'Supply', 'points': [[0, 30], [12, 60]], 'color': 'supply'},
                   {'label': 'Supply − Subsidy', 'points': [[0, 15], [12, 45]], 'color': 'supply',
                    'labelAt': [9.3, 31]}],
        'guides': [[[0, 50], [8, 50]], [[0, 45], [6, 45]], [[0, 35], [8, 35]], [[6, 0], [6, 45]], [[8, 0], [8, 50]]],
        'yTicks': [[75, '$75'], [50, '$50'], [45, '$45'], [35, '$35'], [30, '$30'], [15, '$15']],
        'xTicks': [[2, '2'], [4, '4'], [6, '6'], [8, '8'], [10, '10'], [12, '12']], 'origin': '0',
    },
    'WHEAT': {
        'type': 'table',
        'columns': ['Market price per bushel', 'Quantity supplied (bushels)'],
        'rows': [['$4', '0'], ['$6', '500'], ['$8', '1,000'], ['$10', '1,500']],
    },
}

# Fix 3: stems and one answer
TEXT_FIXES = [('impose a subsidy', 'grant a subsidy'), ('imposes a subsidy', 'grants a subsidy')]
ANSWER_FIX = ('The revenue per electric car sold that producers earn goes down ',
              'The revenue per electric car sold that producers earn goes down')

EU = 'The diagram shows the impact of a subsidy in the market for agricultural products in the EU.  '

# (topic, figure key or None, text, video_start seconds, [(answer, is_correct), ...]) in A-E order
NEW_QUESTIONS = [
    ('pq', 'WHEAT', 'The table shows the bushels of wheat a farmer supplies at each market price. If the government '
                    'grants a subsidy of $2 per bushel of wheat sold, how many bushels will the farmer supply when the '
                    'market price is $6?', 174,
     [('0', False), ('500', False), ('1,000', True), ('1,500', False), ('2,000', False)]),
    ('pq', None, 'The government grants a $500 per-unit subsidy to producers of electric bikes. Which of the following '
                 'describes the effect on the supply curve for electric bikes?', 340,
     [('It shifts downward by $500 at every quantity.', True),
      ('It shifts upward by $500 at every quantity.', False),
      ('It shifts downward by less than $500, because consumers receive part of the subsidy.', False),
      ('It does not shift; quantity supplied moves along the curve.', False),
      ('It shifts to the left, because producers need to sell fewer bikes to earn the same revenue.', False)]),
    ('pq', None, 'A per-unit subsidy is granted to producers of milk. At the original equilibrium price, right after the '
                 'subsidy takes effect, which of the following is true?', 399,
     [('There is a shortage of milk, which pushes the price up.', False),
      ('There is a surplus of milk, which pushes the price down.', True),
      ('There is a surplus of milk, which pushes the price up.', False),
      ('There is a shortage of milk, which pushes the price down.', False),
      ('Quantity demanded equals quantity supplied, so the price does not change.', False)]),

    ('cpg', None, 'Before a subsidy, 1,000 units of a good sell at $20 each. After the government grants producers a '
                  'subsidy of $6 per unit, the price falls to $16 and 1,400 units are sold. Which of the following '
                  'gives consumer expenditure, producer revenue, and the cost to government after the subsidy?', 452,
     [('Consumer expenditure: $22,400; producer revenue: $22,400; cost to government: $8,400', False),
      ('Consumer expenditure: $22,400; producer revenue: $30,800; cost to government: $8,400', True),
      ('Consumer expenditure: $22,400; producer revenue: $30,800; cost to government: $6,000', False),
      ('Consumer expenditure: $30,800; producer revenue: $22,400; cost to government: $8,400', False),
      ('Consumer expenditure: $22,400; producer revenue: $14,000; cost to government: $8,400', False)]),
    ('cpg', 'subswithn.png', EU + 'What area represents total consumer expenditure after the subsidy?', 487,
     [('cjg0', False), ('dkh0', True), ('bih0', False), ('bikd', False), ('akd', False)]),
    ('cpg', 'subswithnumbs.png', EU + 'What is the total cost to the government of financing the subsidy?', 587,
     [('$15', False), ('$90', False), ('$120', True), ('$280', False), ('$400', False)]),
    ('cpg', 'subswithnumbs.png', EU + 'What is the total change to producer revenue as a result of the subsidy?', 544,
     [('Producer revenue increases by $10', False), ('Producer revenue increases by $120', False),
      ('Producer revenue increases by $130', True), ('Producer revenue increases by $400', False),
      ('Producer revenue decreases by $130', False)]),
    ('cpg', None, 'The government grants a per-unit subsidy to producers of a good with a downward-sloping demand curve '
                  'and an upward-sloping supply curve. Which of the following must increase?<br><br>'
                  'I. The quantity of the good consumers buy<br>'
                  'II. Total revenue received by producers<br>'
                  'III. Total consumer expenditure on the good', 489,
     [('I only', False), ('III only', False), ('I and II only', True), ('II and III only', False),
      ('I, II and III', False)]),

    ('surplus', None, 'The government grants a per-unit subsidy to producers in a market with no externalities. At the '
                      'new equilibrium quantity, which of the following is true?', 935,
     [('Marginal benefit equals marginal cost, so the market is allocatively efficient.', False),
      ('Marginal benefit exceeds marginal cost, so there is an underallocation of resources to the good.', False),
      ('Marginal cost exceeds marginal benefit, so there is an overallocation of resources to the good.', True),
      ('Marginal benefit exceeds marginal cost, so there is an overallocation of resources to the good.', False),
      ('Marginal cost exceeds marginal benefit, so there is an underallocation of resources to the good.', False)]),
    ('surplus', None, 'A per-unit subsidy increases consumer surplus by $50,000 and producer surplus by $30,000, and '
                      'costs the government $95,000. What is the deadweight loss from the subsidy?', 768,
     [('$0', False), ('$15,000', True), ('$30,000', False), ('$80,000', False), ('$95,000', False)]),
    ('surplus', 'subswithnumbs.png', EU + 'What is the deadweight loss resulting from the subsidy?', 853,
     [('$15', True), ('$30', False), ('$35', False), ('$70', False), ('$120', False)]),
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

    # Fix 1: rename topics (progress stays with the topic ids), add CPG, move three questions into it
    for old, new in RENAMES.values():
        run("UPDATE question_topic SET name = :new WHERE chapter_id = :c AND name = :old", new=new, old=old, c=chapter_id)
    topics = {key: topic(new) for key, (_, new) in RENAMES.items()}
    topics['cpg'] = topic(CPG)
    moving = [r[0] for pattern in MOVING for r in conn.execute(sa.text(
        "SELECT id FROM question WHERE chapter_id = :c AND topic_id = :f AND text LIKE :t"),
        {'c': chapter_id, 'f': topics['surplus'], 't': pattern}).all()]
    move(moving, topics['surplus'], topics['cpg'])

    # Fix 2: pictures become figures; stems drop "above"
    for name, fig in FIGURES.items():
        if fig['type'] != 'graph':
            continue
        run("UPDATE question SET figure = CAST(:f AS JSON) WHERE chapter_id = :c AND image_url = :u AND figure IS NULL",
            f=json.dumps(fig), c=chapter_id, u=S3 + name)
    run("UPDATE question SET text = replace(text, 'above diagram', 'diagram') "
        "WHERE chapter_id = :c AND image_url IS NOT NULL", c=chapter_id)

    # Fix 3: grant, not impose; trailing space
    for old, new in TEXT_FIXES:
        run("UPDATE question SET text = replace(text, :o, :n) WHERE chapter_id = :c", o=old, n=new, c=chapter_id)
    run("UPDATE answer SET text = :n WHERE text = :o AND question_id IN (SELECT id FROM question WHERE chapter_id = :c)",
        n=ANSWER_FIX[1], o=ANSWER_FIX[0], c=chapter_id)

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
