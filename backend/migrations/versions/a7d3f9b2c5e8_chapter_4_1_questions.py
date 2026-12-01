"""Chapter 4.1: six new questions, four renamed subtopics, four pictures redrawn as figures, wording fixes

Reviewed and approved in the "Chapter 4.1 Question Review" doc (2026-11-30):
  * Fix 1: rename all four topics to the Unit 4 plan's names (progress stays with them).
  * Fix 2: the four tax pictures become figures with the same labels (Graph 2 respaced, with dots on A-G);
    stems drop "above".
  * Fix 3 (Unit 4 plan): PED of -0.3 and -2.5 become 0.3 and 2.5.
  * Fix 4: cigarettes choice D becomes plainly false.
  * Fix 5: "imposing a sales tax on the good will" choices lower-cased; two missing commas.
  * Fix 6: three incidence questions rewatch at 16:54 instead of 16:26; the two consumer/producer price graph
    questions at 9:04 instead of 8:58.
  * New: two on supply/price/quantity, one on revenue, two on surplus/efficiency, one on incidence.

Matched by chapter name, topic name, image_url and question text (ids differ between local and live databases);
each step is a no-op once applied.

Revision ID: a7d3f9b2c5e8
Revises: e9a3c5f7b1d6
Create Date: 2026-11-30
"""
import json

from alembic import op
import sqlalchemy as sa

revision = 'a7d3f9b2c5e8'
down_revision = 'e9a3c5f7b1d6'
branch_labels = None
depends_on = None

CHAPTER = '4.1 Taxes'
RENAMES = {
    'pq': ('Taxes - Impact on price and quantity', 'Tax Effects on Supply, Price and Quantity'),
    'rev': ('Taxes - Impact on Producer Revenue, Consumer Expenditure & Government Revenue',
            'Revenue, Expenditure and Government Revenue'),
    'surplus': ('Taxes - Impact on Social Surplus & Deadweight Loss', 'Surplus, Deadweight Loss and Efficiency'),
    'inc': ('Taxes - Elasticity and Tax Burden', 'Tax Incidence and Elasticity'),
}

S3 = 'https://evtds-seeds.s3.us-east-2.amazonaws.com/'

# Shared not-to-scale geometry for Graphs 1, 3 and 4 (same layout as the old pictures)
DEMAND = {'label': 'Demand', 'points': [[0, 106], [92, 14]], 'color': 'demand'}
SUPPLY = {'label': 'Supply', 'points': [[0, 10], [90, 55]], 'color': 'supply'}
SUPPLY_TAX = {'label': 'Supply + Tax', 'points': [[0, 31], [84, 73]], 'color': 'supply'}
AXES = {'x': {'label': 'Quantity', 'max': 100}, 'y': {'label': 'Price', 'max': 115}}
NUMBERED_GUIDES = [[[0, 56], [50, 56]], [[0, 42], [64, 42]], [[0, 35], [50, 35]], [[50, 0], [50, 56]],
                   [[64, 0], [64, 42]]]
NUMBERED_TICKS = {'yTicks': [[106, '25'], [56, '14'], [42, '10'], [35, '9'], [10, '3']],
                  'xTicks': [[50, '90'], [64, '100']], 'origin': '0'}


def dot(at, label, pos):
    return {'at': at, 'label': label, 'pos': pos, 'dot': True, 'color': 'black'}


FIGURES = {
    'TaxCalcDiagram.png': {
        'type': 'graph', **AXES,
        'alt': 'Demand, Supply, and Supply + Tax. Before the tax, equilibrium is at Q and $5.00. After the tax, '
               'quantity is Q′; consumers pay $5.80 and producers receive $4.80. Supply + Tax is at $6.00 at '
               'quantity Q.',
        'curves': [DEMAND, SUPPLY, SUPPLY_TAX],
        'guides': [[[0, 63], [64, 63]], [[0, 56], [50, 56]], [[0, 42], [64, 42]], [[0, 35], [50, 35]],
                   [[50, 0], [50, 56]], [[64, 0], [64, 63]]],
        'yTicks': [[63, '$6.00'], [56, '$5.80'], [42, '$5.00'], [35, '$4.80']],
        'xTicks': [[50, 'Q′'], [64, 'Q']],
    },
    'TaxRevCalcDiagram_1.png': {
        'type': 'graph',
        'alt': 'Demand, Supply, and Supply + Tax with prices P1 to P4, quantities Q1 to Q3, and points A to G. '
               'Before the tax, equilibrium is F at P3 and Q3. After the tax, equilibrium is C at P2 and Q2; G is on '
               'Supply at Q2 and P4.',
        'x': {'label': 'Quantity', 'max': 100}, 'y': {'label': 'Price', 'max': 100},
        'curves': [{'label': 'Demand', 'points': [[0, 95], [90, 14]], 'color': 'demand'},
                   {'label': 'Supply', 'points': [[0, 4], [90, 40]], 'color': 'supply'},
                   {'label': 'Supply + Tax', 'points': [[0, 30], [84, 63.6]], 'color': 'supply'}],
        'guides': [[[0, 58], [70, 58]], [[0, 50], [50, 50]], [[0, 32], [70, 32]], [[0, 24], [50, 24]],
                   [[41.1, 0], [41.1, 58]], [[50, 0], [50, 50]], [[70, 0], [70, 58]]],
        'yTicks': [[58, 'P1'], [50, 'P2'], [32, 'P3'], [24, 'P4']],
        'xTicks': [[41.1, 'Q1'], [50, 'Q2'], [70, 'Q3']], 'origin': '0',
        'points': [dot([41.1, 58], 'A', 'nw'), dot([70, 58], 'B', 'n'), dot([50, 50], 'C', 'ne'),
                   dot([41.1, 32], 'D', 'nw'), dot([50, 32], 'E', 'ne'), dot([70, 32], 'F', 'e'),
                   dot([50, 24], 'G', 'se')],
    },
    'TaxPsCsCalc_1.png': {
        'type': 'graph', **AXES,
        'alt': 'Demand starts at a price of 25 and Supply at 3. Before the tax, equilibrium is a price of 10 and '
               'quantity 100. After the tax (Supply + Tax), quantity is 90, consumers pay 14 and producers receive 9.',
        'curves': [DEMAND, SUPPLY, SUPPLY_TAX], 'guides': NUMBERED_GUIDES, **NUMBERED_TICKS,
    },
    '5DollarTaxCalc_1.png': {
        'type': 'graph', **AXES,
        'alt': 'Demand starts at a price of 25 and Supply at 3. Equilibrium is a price of 10 and quantity 100. Dashed '
               'lines mark a quantity of 90, where Demand is at 14 and Supply is at 9.',
        'curves': [DEMAND, SUPPLY], 'guides': NUMBERED_GUIDES, **NUMBERED_TICKS,
    },
    'LOBSTER': {
        'type': 'table',
        'columns': ['Market price per pound', 'Quantity supplied (pounds per day)'],
        'rows': [['$20', '0'], ['$25', '50'], ['$30', '100'], ['$35', '150']],
    },
}

# Fix 2 stem rewording, applied only to the pictured questions
STEM_FIXES = [('The diagram above shows', 'The diagram shows'), ('In the graph above,', 'In the graph,'),
              ('depicted in the diagram above.', 'depicted in the diagram.')]

# Fix 3: question text
PED_OLD = ('Assume that price elasticity of demand for good A is -0.3 and price elasticity of demand for good B is '
           '-2.5.  Assume goods A and B have identical supply curves.  If a per-unit excise tax of the same amount is '
           'imposed on both goods, which of the following is true?')
PED_NEW = PED_OLD.replace('-0.3', '0.3').replace('-2.5', '2.5')

# Fixes 4 and 5: answers rewritten in place (question text start, old answer, new answer); id order is unchanged
CIGS = 'Assume demand for cigarettes is inelastic'
WILL = 'If the demand for a good is downward sloping and supply is upward sloping, imposing a sales tax on the good will'
REV_Q = 'Producer revenue before and after tax is:'
EXP_Q = 'Total consumer expenditure before and after tax is:'
ANSWER_FIXES = [
    (CIGS, 'Percentage increase in price of cigarettes will exceed the percentage increase in quantity demanded',
     'Percentage decrease in quantity demanded will exceed the percentage increase in price of cigarettes'),
    (WILL, 'Result in no change to price paid by consumers', 'result in no change to the price paid by consumers'),
    (WILL, 'Result in no change to after tax revenue received by producers',
     'result in no change to after-tax revenue received by producers'),
    (WILL, 'Increase after tax revenue received by producers', 'increase after-tax revenue received by producers'),
    (WILL, 'Decrease after tax revenue received by producers', 'decrease after-tax revenue received by producers'),
    (WILL, 'Not change total expenditure by consumers', 'not change total expenditure by consumers'),
    (REV_Q, 'Producer Revenue Before Tax: $810 Producer Revenue After Tax: $1,310',
     'Producer Revenue Before Tax: $810, Producer Revenue After Tax: $1,310'),
    (EXP_Q, 'Consumer Expenditure Before Tax: $810 Consumer Expenditure After Tax: $1,310',
     'Consumer Expenditure Before Tax: $810, Consumer Expenditure After Tax: $1,310'),
]

# Fix 6: rewatch times (question text start, old seconds, new seconds)
INCIDENCE_STARTS = ['If market demand for a good is elastic and supply is inelastic',
                    'Assume that supply of wheat is relatively price inelastic',
                    'Assume demand for luxury cars faces PED of 1.5']
PRICE_PAID = '%price paid by consumers and price received by producers after the tax is paid?'

# (topic, figure key or None, text, video_start seconds, [(answer, is_correct), ...]) in A-E order
NEW_QUESTIONS = [
    ('pq', None, 'The government imposes a $3 per-meal tax on sellers of Chinese food. Which of the following describes '
                 'the effect on the supply curve for Chinese food?', 328,
     [('It shifts upward by $3 at every quantity.', True),
      ('It shifts downward by $3 at every quantity.', False),
      ('It shifts upward by less than $3, because consumers pay part of the tax.', False),
      ('It does not shift; quantity supplied moves along the curve.', False),
      ('It shifts to the right, because sellers must sell more meals to pay the tax.', False)]),
    ('pq', 'LOBSTER', 'The table shows the pounds of lobster a fisher supplies per day at each market price. If the '
                      'government imposes a tax of $5 per pound of lobster sold, how many pounds will the fisher '
                      'supply when the market price is $35?', 225,
     [('0', False), ('50', False), ('100', True), ('150', False), ('200', False)]),

    ('rev', None, 'Before a tax, concert tickets sell for $50 each and 2,000 tickets are sold. After the government '
                  'imposes a $5 per-ticket tax on sellers, the price rises to $54 and 1,500 tickets are sold. Which of '
                  'the following gives consumer expenditure, producer revenue after paying the tax, and government '
                  'revenue after the tax is imposed?', 505,
     [('Consumer expenditure: $81,000; producer revenue: $73,500; government revenue: $7,500', True),
      ('Consumer expenditure: $81,000; producer revenue: $81,000; government revenue: $7,500', False),
      ('Consumer expenditure: $81,000; producer revenue: $75,000; government revenue: $7,500', False),
      ('Consumer expenditure: $100,000; producer revenue: $73,500; government revenue: $10,000', False),
      ('Consumer expenditure: $81,000; producer revenue: $73,500; government revenue: $10,000', False)]),

    ('surplus', None, 'A per-unit tax is imposed on a good in a market with no externalities. At the new equilibrium '
                      'quantity, which of the following is true?', 839,
     [('Marginal benefit equals marginal cost, so the market is allocatively efficient.', False),
      ('Marginal benefit exceeds marginal cost, so there is an underallocation of resources to the good.', True),
      ('Marginal cost exceeds marginal benefit, so there is an overallocation of resources to the good.', False),
      ('Marginal benefit exceeds marginal cost, so there is an overallocation of resources to the good.', False),
      ('Marginal cost exceeds marginal benefit, so there is an underallocation of resources to the good.', False)]),
    ('surplus', None, 'A per-unit tax reduces consumer surplus by $4,500 and producer surplus by $1,500, and the '
                      'government collects $5,000 in tax revenue. What is the deadweight loss from the tax?', 798,
     [('$0', False), ('$1,000', True), ('$5,000', False), ('$6,000', False), ('$11,000', False)]),

    ('inc', None, 'A $6 per-unit tax on sellers raises the equilibrium price of a good from $30 to $32. Which of the '
                  'following is true?', 867,
     [('Consumers pay $2 of the tax per unit and producers pay $4, so supply is more inelastic than demand.', True),
      ('Consumers pay $2 of the tax per unit and producers pay $4, so demand is more inelastic than supply.', False),
      ('Consumers pay $4 of the tax per unit and producers pay $2, so demand is more inelastic than supply.', False),
      ('Consumers pay $4 of the tax per unit and producers pay $2, so supply is more inelastic than demand.', False),
      ('Consumers pay all $6 of the tax, so demand is perfectly inelastic.', False)]),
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
    for old, new in RENAMES.values():
        run("UPDATE question_topic SET name = :new WHERE chapter_id = :c AND name = :old", new=new, old=old, c=chapter_id)
    topics = {key: topic(new) for key, (_, new) in RENAMES.items()}

    # Fix 6 (first, while the price-paid questions still carry their image_url match): rewatch times
    for start in INCIDENCE_STARTS:
        run("UPDATE question SET video_start = 1014 WHERE chapter_id = :c AND text LIKE :t AND video_start = 986",
            c=chapter_id, t=start + '%')
    run("UPDATE question SET video_start = 544 WHERE chapter_id = :c AND text LIKE :t AND video_start = 538",
        c=chapter_id, t=PRICE_PAID)

    # Fix 2: pictures become figures; stems drop "above"
    for name, fig in FIGURES.items():
        if fig['type'] != 'graph':
            continue
        run("UPDATE question SET figure = CAST(:f AS JSON) WHERE chapter_id = :c AND image_url = :u AND figure IS NULL",
            f=json.dumps(fig), c=chapter_id, u=S3 + name)
    for old, new in STEM_FIXES:
        run("UPDATE question SET text = replace(text, :o, :n) WHERE chapter_id = :c AND image_url IS NOT NULL",
            o=old, n=new, c=chapter_id)

    # Fix 3: PED without minus signs
    run("UPDATE question SET text = :n WHERE chapter_id = :c AND text = :o", n=PED_NEW, o=PED_OLD, c=chapter_id)

    # Fixes 4 and 5: answer wording
    for start, old, new in ANSWER_FIXES:
        run("UPDATE answer SET text = :n WHERE text = :o AND question_id IN "
            "(SELECT id FROM question WHERE chapter_id = :c AND text LIKE :q)",
            n=new, o=old, c=chapter_id, q='%' + start + '%')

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
