"""Chapter 2.7 FRQs: two FRQs, twelve points

Approved in the "Chapter 2.7 FRQ Review" doc (2026-12-07): kept the point count; 1(g) also earns with "social
surplus is maximized at equilibrium" or "consumer surplus falls"; FRQ 2 has Gus at $200 so students find the
equilibrium price in a new part (a). After the grading test (2026-12-07): counting a buyer or seller who does not
trade (Dee's −$60, Hal's −$70) loses the point in 2(b)/2(c), and 2(d) gets no consistency credit for a total built
on that mistake.
FRQ 1 (skateboards) is answered on the graph builder with no curve shift: label the equilibrium, shade consumer and
producer surplus, then typed calculations and a price above equilibrium. FRQ 2 (used game consoles) is typed from a
buyer and seller table. Parts are tagged with the 2.7 topics so scores count toward topic mastery.

Matched by chapter and topic name (ids differ between local and live databases); every step is a
no-op once applied.

Revision ID: b4e8d2a6f1c3
Revises: a3d7e1c9f5b2
Create Date: 2026-12-07
"""
from alembic import op
import sqlalchemy as sa

revision = 'b4e8d2a6f1c3'
down_revision = 'a3d7e1c9f5b2'
branch_labels = None
depends_on = None

CHAPTER = '2.7 Consumer Surplus, Producer Surplus, and Social Surplus'
CS = 'Consumer Surplus'
PS = 'Producer Surplus'
SOCIAL = 'Social Surplus'

WORK_NOTE = (' Writing the calculation with the numbers (for example ½ × 50 × 10 = 250) counts as work shown; '
             'dollar signs and labels are not required. A correct number with no work does not earn the point.')

# Demand P = 18 − 0.2Q, Supply P = 3 + 0.1Q: equilibrium $8, 50. CS 250, PS 125, social surplus 375.
# At $12: Q_D 30 (Q_S 90 is off the grid); Supply at 30 is $6. CS 90, PS 225, social surplus 315.
SKATEBOARD_GRAPH = {
    'x': {'max': 90, 'step': 10},
    'y': {'max': 18, 'step': 1, 'prefix': '$'},
    'curves': [{'id': 'D', 'a': 18, 'b': -0.2}, {'id': 'S', 'a': 3, 'b': 0.1}],
    'labels': {
        'axisY': ['Price', 'Quantity'],
        'axisX': ['Quantity', 'Price'],
        'curve': ['Demand', 'Supply'],
        'price': ['P_E', 'P_1'],
        'qty': ['Q_E', 'Q_D', 'Q_S'],
    },
    'labelHelp': {'P_E': 'equilibrium price', 'P_1': 'another price', 'Q_E': 'equilibrium quantity',
                  'Q_D': 'quantity demanded', 'Q_S': 'quantity supplied'},
    'noShift': True,
    'shades': [
        {'id': 'cs', 'name': 'Consumer surplus', 'short': 'consumer surplus', 'color': '--u2'},
        {'id': 'ps', 'name': 'Producer surplus', 'short': 'producer surplus', 'color': '--u4'},
    ],
    'derived': {
        'E0': {'cross': ['D', 'S'], 'desc': 'Equilibrium, where Demand crosses Supply'},
    },
    'example': {
        'axes': {'x': 'Quantity', 'y': 'Price'},
        'curves': [
            {'id': 'D', 'base': 'D', 'a': 18, 'b': -0.2, 'label': 'Demand'},
            {'id': 'S', 'base': 'S', 'a': 3, 'b': 0.1, 'label': 'Supply'},
        ],
        'points': [{'q': 50, 'p': 8}],
        'priceLabels': {'8.00': 'P_E'},
        'qtyLabels': {'50.00': 'Q_E'},
        'shades': [{'cat': 'cs', 'q': 10, 'p': 10}, {'cat': 'ps', 'q': 10, 'p': 6}],
        'nextId': 1,
    },
}

# Equilibrium $200, 3 (Ana, Ben, Cal buy; Eli, Fay, Gus sell). CS 180, PS 170, social surplus 350.
# At $150 only Eli and Fay sell: 2 consoles.
CONSOLE_TABLE = {
    'type': 'table',
    'caption': 'Buyers and sellers of used game consoles',
    'columns': ['Buyer', 'Most willing to pay', 'Seller', 'Least willing to accept'],
    'rows': [['Ana', '$320', 'Eli', '$80'],
             ['Ben', '$260', 'Fay', '$150'],
             ['Cal', '$200', 'Gus', '$200'],
             ['Dee', '$140', 'Hal', '$270']],
}

# Parts: (label, topic, rewatch seconds, prompt, rubric, sample that earns, sample that does not, kind, check)
FRQS = [
    {
        'title': 'Skateboards',
        'stem': 'The market for skateboards in a city is perfectly competitive. The graph shows the weekly market '
                'demand and supply curves for skateboards.',
        'graph': SKATEBOARD_GRAPH,
        'parts': [
            ('a', SOCIAL, 412,
             'Label both axes and both curves. Mark the equilibrium point, and label the equilibrium price P_E and '
             'the equilibrium quantity Q_E.',
             'Axes labeled Price and Quantity; the downward curve labeled Demand and the upward curve labeled '
             'Supply; the equilibrium ($8, 50) marked and labeled P_E and Q_E.',
             'All labels correct, with the point marked where the curves cross.',
             'Curves labeled the wrong way round, or Q_E placed at a quantity other than 50.',
             'graph', {'type': 'labels', 'axes': {'x': 'Quantity', 'y': 'Price'},
                       'curves': {'D': 'Demand', 'S': 'Supply'}, 'point': 'E0', 'price': 'P_E', 'qty': 'Q_E'}),
            ('b', CS, 262,
             'Shade the area that represents consumer surplus at equilibrium.',
             'The triangle below Demand and above P_E, from 0 to Q_E, shaded as consumer surplus.',
             'Shades the triangle above $8.',
             'Shades below $8, or the whole area under Demand.',
             'graph', {'type': 'shade', 'shade': 'cs',
                       'polygon': [[0, 'E0.p'], ['E0.q', 'E0.p'], [0, 18]],
                       'where': 'below Demand and above PE, from 0 out to QE'}),
            ('c', PS, 374,
             'Shade the area that represents producer surplus at equilibrium.',
             'The triangle above Supply and below P_E, from 0 to Q_E, shaded as producer surplus.',
             'Shades the triangle between $3 and $8.',
             'Shades the consumer surplus triangle.',
             'graph', {'type': 'shade', 'shade': 'ps',
                       'polygon': [[0, 'E0.p'], ['E0.q', 'E0.p'], [0, 3]],
                       'where': 'above Supply and below PE, from 0 out to QE'}),
            ('d', CS, 262,
             'Calculate consumer surplus at equilibrium. Show your work.',
             '$250, with ½ × 50 × ($18 − $8) shown. The number and the work are both needed. Leaving out the ½ '
             '(50 × 10 = 500) does not earn the point.' + WORK_NOTE,
             '½ × 50 × 10 = $250',
             '"$250" (no work), or "50 × 10 = $500" (no ½).',
             'text', None),
            ('e', SOCIAL, 429,
             'Calculate social surplus at equilibrium. Show your work.',
             '$375, shown either as consumer surplus plus producer surplus ($250 + ½ × 50 × ($8 − $3) = $250 + $125) '
             'or as one triangle, ½ × 50 × ($18 − $3). The number and the work are both needed. Consistency: the '
             "student's own consumer surplus from (d) plus a correct producer surplus ($125, with work) earns the "
             'point. Consumer surplus alone ($250) does not earn it.' + WORK_NOTE.replace(
                 '½ × 50 × 10 = 250', '250 + 125 = 375'),
             'PS = ½ × 50 × 5 = 125. 250 + 125 = $375',
             '"$250" (consumer surplus only), or "$375" (no work).',
             'text', None),
            ('f', SOCIAL, 481,
             'Suppose the price of a skateboard is $12. How many skateboards are bought and sold? Explain.',
             '30, because at $12 buyers want only 30 skateboards, and sellers cannot sell more than buyers will buy '
             '(quantity demanded is the limiting factor). The number and the reason are both needed. 90 (the '
             'quantity supplied) does not earn the point.',
             'Sellers would like to sell 90, but people only buy 30 at $12, so 30 are sold.',
             '"90, because that\'s how many are supplied." or "30." (no reason)',
             'text', None),
            ('g', SOCIAL, 481,
             'Is social surplus at a price of $12 greater than, less than, or equal to social surplus at '
             'equilibrium? Explain.',
             'Less, with a reason. Any of these reasons earns the point: fewer skateboards are traded (30 instead of '
             '50), so the surplus from the 31st through 50th skateboards is lost; social surplus is maximized at '
             'equilibrium (no other price gives a higher total); or consumer surplus falls. Consistency: if the '
             "student's (f) gave a quantity below 50, the same fewer-trades reasoning with that quantity earns. "
             '"Less" with no reason, or a reason with no link to quantity or surplus ("because the price is '
             'higher"), does not earn the point.',
             'Less. Only 30 get sold instead of 50, so the surplus from those 20 trades is gone.',
             '"Less." (no reason), "Less, because the price is higher." or "Equal, because what buyers lose sellers '
             'gain."',
             'text', None),
        ],
    },
    {
        'title': 'Used game consoles',
        'stem': 'Four people want to buy a used game console and four people want to sell one. The table shows the '
                'most each buyer is willing to pay and the least each seller is willing to accept.',
        'figure': CONSOLE_TABLE,
        'parts': [
            ('a', SOCIAL, 135,
             'Identify the equilibrium price and quantity of used game consoles. Explain.',
             '$200 and 3, because at $200 three buyers (Ana, Ben, Cal) are willing to buy and three sellers (Eli, '
             'Fay, Gus) are willing to sell, so quantity demanded equals quantity supplied. The price, the quantity '
             'and the reason are all needed.',
             '$200 and 3. At $200 three people will buy and three will sell.',
             '"$200, 3." (no reason), or "$150, because that\'s in the middle."',
             'text', None),
            ('b', CS, 196,
             'Calculate total consumer surplus at the equilibrium price. Show your work.',
             '$180, with ($320 − $200) + ($260 − $200) shown; adding Cal\'s $0 is fine. The number and the work are '
             "both needed. Dee does not buy at $200, so subtracting her \"negative surplus\" "
             "(120 + 60 + 0 − 60 = $120) does not earn the point. Consistency: using the price from the student's (a) "
             "earns the point. One buyer's surplus alone does not earn it."
             + WORK_NOTE.replace('½ × 50 × 10 = 250', '120 + 60 = 180'),
             '120 + 60 + 0 = $180',
             '"$180" (no work), or "320 − 200 = $120" (Ana only).',
             'text', None),
            ('c', PS, 325,
             'Calculate total producer surplus at the equilibrium price. Show your work.',
             '$170, with ($200 − $80) + ($200 − $150) shown; adding Gus\'s $0 is fine. The number and the work are '
             "both needed. Hal does not sell at $200, so subtracting his \"negative surplus\" "
             "(120 + 50 + 0 − 70 = $100) does not earn the point. Consistency: using the price from the student's (a) "
             "earns the point. One seller's surplus alone does not earn it."
             + WORK_NOTE.replace('½ × 50 × 10 = 250', '120 + 50 = 170'),
             '120 + 50 + 0 = $170',
             '"$170" (no work), or "200 − 80 = $120" (Eli only).',
             'text', None),
            ('d', SOCIAL, 429,
             'Calculate social surplus at the equilibrium price. Show your work.',
             "$350, as consumer surplus plus producer surplus (180 + 170). Consistency: the student's own (b) plus "
             '(c) earns the point, except when (b) or (c) subtracted the surplus of someone who does not trade (Dee or '
             'Hal): a total built on that mistake (for example 120 + 170 = $290) does not earn it. Subtracting the two '
             'does not earn it.'
             + WORK_NOTE.replace('½ × 50 × 10 = 250', '180 + 170 = 350'),
             '180 + 170 = $350',
             '"$350" (no work), or "180 − 170 = $10".',
             'text', None),
            ('e', SOCIAL, 539,
             'Suppose the price were $150 instead. How many consoles would be bought and sold? Explain.',
             '2, because only Eli and Fay are willing to sell at $150, and buyers can only buy what is for sale '
             '(quantity supplied is the limiting factor). The number and the reason are both needed. 3 (the '
             'quantity demanded) does not earn the point.',
             'Three buyers want one, but only Eli and Fay will sell for $150, so 2.',
             '"3, because Ana, Ben and Cal want to buy." or "2." (no reason)',
             'text', None),
        ],
    },
]


def upgrade():
    conn = op.get_bind()
    chapter_id = conn.execute(sa.text("SELECT id FROM chapter WHERE name = :n"), {'n': CHAPTER}).scalar()
    if chapter_id is None:
        return
    topics = dict(conn.execute(sa.text("SELECT name, id FROM question_topic WHERE chapter_id = :c"),
                               {'c': chapter_id}).fetchall())
    frq_table = sa.table('frq', sa.column('id'), sa.column('chapter_id'), sa.column('order'),
                         sa.column('title'), sa.column('stem'), sa.column('figure', sa.JSON()),
                         sa.column('graph', sa.JSON()))
    part_table = sa.table('frq_part', sa.column('frq_id'), sa.column('topic_id'), sa.column('order'),
                          sa.column('label'), sa.column('prompt'), sa.column('rubric'), sa.column('sample_full'),
                          sa.column('sample_miss'), sa.column('video_start'), sa.column('kind'),
                          sa.column('check', sa.JSON()))

    for order, frq in enumerate(FRQS, start=1):
        exists = conn.execute(sa.text("SELECT id FROM frq WHERE chapter_id = :c AND title = :t"),
                              {'c': chapter_id, 't': frq['title']}).scalar()
        if exists:
            continue
        frq_id = conn.execute(frq_table.insert().values(
            chapter_id=chapter_id, order=order, title=frq['title'], stem=frq['stem'],
            figure=frq.get('figure'), graph=frq.get('graph')).returning(frq_table.c.id)).scalar()
        for p_order, (label, topic, start, prompt, rubric, full, miss, kind, check) in enumerate(frq['parts'], start=1):
            conn.execute(part_table.insert().values(
                frq_id=frq_id, topic_id=topics[topic], order=p_order, label=label, prompt=prompt, rubric=rubric,
                sample_full=full, sample_miss=miss, video_start=start, kind=kind, check=check))


def downgrade():
    pass
