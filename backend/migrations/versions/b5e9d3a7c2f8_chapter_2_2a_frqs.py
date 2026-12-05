"""Chapter 2.2a FRQs: three FRQs, fourteen points

Approved in the "Chapter 2.2a FRQ Review" doc (2026-12-05), every open question kept as drafted. Mirrors 2.1a.
FRQ 1 (sourdough) is on the graph builder with a supply curve only: students label S_1 and the point at $6, shift
supply left by any amount after the price of flour rises (the video gives no size), and mark Q_2 on their own S_2 at
the same price; (d) is typed. FRQ 2 (corn) is typed, one part per supply shifter. FRQ 3 (chicken wings) is typed from
a before/after supply table. Parts are tagged with the 2.2a topics so scores count toward topic mastery.

Matched by chapter and topic name (ids differ between local and live databases); every step is a
no-op once applied.

Revision ID: b5e9d3a7c2f8
Revises: a9d4f2c7e8b3
Create Date: 2026-12-05
"""
from alembic import op
import sqlalchemy as sa

revision = 'b5e9d3a7c2f8'
down_revision = 'a9d4f2c7e8b3'
branch_labels = None
depends_on = None

CHAPTER = '2.2a Non-Price Determinants of Supply'
SHIFTERS = 'The Supply Shifters'
CHANGE = 'Change in Supply vs Change in Quantity Supplied'

WORK_NOTE = (' Writing the calculation with the numbers (for example 800 − 400 = 400) counts as work shown; '
             'labels are not required. A correct number with no work does not earn the point.')
REASON_NOTE = ' The direction and the reason are both needed; a direction with no reason does not earn the point.'
QS_NOTE = (' The answer must be about supply: saying quantity supplied increases or decreases does not earn the '
           'point, because a non-price determinant shifts supply rather than moving along it.')

# Supply P = 2 + 0.1Q. At $6, quantity supplied is 40. A rise in the price of flour shifts supply left, which on the
# builder is an upward shift: any amount earns (b); (c) is read from the student's own S_2 at $6.
BREAD_GRAPH = {
    'x': {'max': 100, 'step': 10},
    'y': {'max': 12, 'step': 1, 'prefix': '$'},
    'curves': [{'id': 'S', 'a': 2, 'b': 0.1}],
    'labels': {
        'axisY': ['Price', 'Quantity'],
        'axisX': ['Quantity', 'Price'],
        'curve': ['S_1', 'S_2', 'D'],
        'price': ['P_1'],
        'qty': ['Q_1', 'Q_2'],
    },
    'labelHelp': {'P_1': 'the current price', 'Q_1': 'quantity supplied on S1', 'Q_2': 'quantity supplied on S2',
                  'D': 'demand'},
    'shades': [],
    'derived': {
        'A': {'on': 'S', 'atP': 6, 'desc': 'S1 at the $6 price'},
        'S2': {'shiftOf': 'S', 'dir': 'up', 'label': 'S_2'},
        'B': {'on': 'S2', 'atP': 6, 'desc': "The student's S2 at the $6 price"},
    },
    'example': {
        'axes': {'x': 'Quantity', 'y': 'Price'},
        'curves': [
            {'id': 'S', 'base': 'S', 'a': 2, 'b': 0.1, 'label': 'S_1'},
            {'id': 'c1', 'of': 'S', 'a': 4, 'b': 0.1, 'label': 'S_2'},
        ],
        'points': [{'q': 40, 'p': 6}, {'q': 20, 'p': 6}],
        'priceLabels': {'6.00': 'P_1'},
        'qtyLabels': {'40.00': 'Q_1', '20.00': 'Q_2'},
        'shades': [],
        'nextId': 2,
    },
}

WINGS_TABLE = {
    'type': 'table',
    'caption': 'Weekly supply of chicken wings',
    'columns': ['Price per pound', 'Quantity supplied before (pounds)', 'Quantity supplied after (pounds)'],
    'rows': [['$5', '800', '1,000'],
             ['$4', '600', '800'],
             ['$3', '400', '600']],
}

# Parts: (label, topic, rewatch seconds, prompt, rubric, sample that earns, sample that does not, kind, check)
FRQS = [
    {
        'title': 'Sourdough bread',
        'stem': 'The graph shows the daily supply of sourdough loaves from the bakeries in a town. The price of a '
                'loaf is $6.',
        'graph': BREAD_GRAPH,
        'parts': [
            ('a', CHANGE, 24,
             'Label both axes and the supply curve S_1. Mark the point on S_1 at the current price, and label the '
             'price P_1 and the quantity Q_1.',
             'Axes labeled Price and Quantity; the curve labeled S_1; the point on S_1 at $6 marked, with $6 labeled '
             'P_1 and 40 labeled Q_1.',
             'All labels in place, with the point marked at 40 loaves and $6.',
             'Q_1 placed at a quantity other than 40, or the curve labeled D.',
             'graph', {'type': 'labels', 'axes': {'x': 'Quantity', 'y': 'Price'}, 'curves': {'S': 'S_1'},
                       'point': 'A', 'price': 'P_1', 'qty': 'Q_1', 'where': 'on the supply curve at $6'}),
            ('b', CHANGE, 273,
             'The price of flour rises. Show the effect on the graph, and label the new curve S_2.',
             'Supply shifted to the left (up) by any amount, with the new curve labeled S_2.',
             'Any leftward shift of the supply curve, labeled S_2.',
             'Shifted to the right, or a new point slid down along S_1 with no new curve.',
             'graph', {'type': 'shift', 'curve': 'S2', 'label': 'S_2', 'baseName': 'S_1',
                       'msgs': {'wrongDir': 'Flour makes bread more expensive to produce, so supply decreases: '
                                            'shift S<sub>1</sub> to the left.',
                                'ok': 'Supply shifted left and labeled S<sub>2</sub>.'}}),
            ('c', CHANGE, 273,
             'The price stays at $6. Mark the point on S_2 at the price P_1, and label the new quantity Q_2.',
             "The point on the student's own S_2 at $6 marked, with that quantity labeled Q_2.",
             'A point on S_2 at $6, with Q_2 below it.',
             'A point on S_1, or on S_2 at a different price.',
             'graph', {'type': 'point', 'point': 'B', 'qty': 'Q_2', 'where': 'on the new supply curve at $6'}),
            ('d', SHIFTERS, 255,
             'Identify the non-price determinant of supply that changed in (b).',
             'The cost of inputs (the cost of production, or factors of production). Saying that bread costs more to '
             'make earns the point. "The price of flour" alone does not earn it, because it does not name the '
             'determinant; neither does "the price of related goods" or "technology".',
             'The cost of inputs: flour costs more, so bread is more expensive to make.',
             '"The price of flour"',
             'text', None),
        ],
    },
    {
        'title': 'Corn',
        'stem': 'Farmers in a region grow corn. They can use the same land, equipment and workers to grow wheat '
                'instead, and they can store harvested corn to sell later. Each part below describes a separate '
                'change; assume nothing else changes.',
        'parts': [
            ('a', SHIFTERS, 419,
             'The price of wheat rises. What happens to the supply of corn? Explain.',
             'Supply of corn decreases, because corn and wheat are competitive supply goods: farmers use the land to '
             'grow more wheat, which now sells for more. The reason must name competitive supply goods or say that '
             'farmers switch the same land (or other inputs) to wheat. Treating wheat as a substitute that buyers '
             'switch to does not earn the point.' + REASON_NOTE + QS_NOTE,
             "Decreases. They're competitive supply goods, so farmers switch their land to wheat.",
             '"Increases, because wheat is a substitute and people buy corn instead."',
             'text', None),
            ('b', SHIFTERS, 304,
             'The government gives corn farmers a subsidy of $0.50 for every bushel they sell. What happens to the '
             'supply of corn? Explain.',
             'Supply increases, because the subsidy pays farmers more for each bushel (lowering their cost), making '
             'them more willing to produce. Saying the government gives farmers money for each bushel is enough of '
             'a reason.' + REASON_NOTE + QS_NOTE,
             'Increases. The subsidy gives farmers money for each bushel, so they want to grow more.',
             '"Increases." (no reason)',
             'text', None),
            ('c', SHIFTERS, 361,
             'A new seed lets farmers grow more corn on each acre. What happens to the supply of corn? Explain.',
             'Supply increases, because of better technology (it raises productivity and lowers the cost of each '
             'bushel). Naming better or new technology is enough of a reason; the productivity or cost link is not '
             'required.' + REASON_NOTE + QS_NOTE,
             'Increases. Better technology means more corn per acre at a lower cost.',
             '"Quantity supplied increases."',
             'text', None),
            ('d', SHIFTERS, 380,
             'Farmers expect the price of corn to rise next year. What happens to the supply of corn this year? '
             'Explain.',
             'Supply decreases this year, because farmers store corn to sell later at the higher price.'
             + REASON_NOTE + QS_NOTE,
             "Decreases. Farmers hold on to their corn and sell it next year when it's worth more.",
             '"Increases, because farmers want the higher price."',
             'text', None),
            ('e', SHIFTERS, 538,
             'Many corn farmers retire and sell their land to housing developers, so fewer farms grow corn. What '
             'happens to the supply of corn? Explain.',
             'Supply decreases, because there are fewer firms (sellers) in the market.' + REASON_NOTE + QS_NOTE,
             'Decreases, since there are fewer farms producing corn.',
             '"Decreases." (no reason)',
             'text', None),
        ],
    },
    {
        'title': 'Chicken wings',
        'stem': 'The table shows the weekly supply of chicken wings in a region before and after one change in the '
                'market.',
        'figure': WINGS_TABLE,
        'parts': [
            ('a', CHANGE, 224,
             'Did the supply of chicken wings increase or decrease? Explain, using numbers from the table.',
             'Supply increased, because quantity supplied is greater at every price, citing at least one price with '
             'both its before and after quantities (for example 600 to 800 pounds at $4). "Farmers make more wings" '
             'with no numbers from the table does not earn the point, and neither does a difference alone with no '
             'price and quantities ("200 more at every price").',
             "Increased. At $4, sellers now offer 800 pounds instead of 600, and it's higher at every price.",
             '"Increased, because farmers make more wings." (no numbers)',
             'text', None),
            ('b', CHANGE, 24,
             'Before the change, the price rises from $3 to $5. Calculate the change in quantity supplied. Show '
             'your work.',
             'Quantity supplied increases by 400 pounds: 800 − 400 = 400. The answer must say it rises (or write '
             '+400); "400" with no direction does not earn the point. Using the after column (1,000 − 600) does not '
             'earn it, even though it also gives 400. The subtraction must be shown: giving the two quantities with '
             'no calculation ("it rises from 400 to 800") does not earn it.' + WORK_NOTE,
             '800 − 400 = 400, so it rises by 400.',
             '"400" (no work and no direction)',
             'text', None),
            ('c', CHANGE, 153,
             'Is the change in (b) a change in supply or a change in quantity supplied? Explain.',
             'A change in quantity supplied, because only the price of chicken wings changed, so sellers move along '
             'the same supply curve and supply does not shift. The name and the reason are both needed.',
             'Quantity supplied. The price of wings changed, which moves along the curve instead of shifting it.',
             '"Supply increased, because sellers make more when the price is higher."',
             'text', None),
            ('d', SHIFTERS, 485,
             'Chicken wings and chicken breasts come from the same chickens. Assume the change in the table was '
             'caused by a change in the price of chicken breasts. Did the price of chicken breasts rise or fall? '
             'Explain.',
             'The price of chicken breasts rose: farmers raise more chickens to sell more breasts, so more wings come '
             'with them (joint supply goods), and the supply of wings increases. Consistency: if (a) said supply '
             'decreased, "fell" with the joint-supply reason earns the point.' + REASON_NOTE,
             'Rose. Wings and breasts are joint supply goods, so more chickens for breasts means more wings too.',
             '"Fell, because farmers would make wings instead." (treats them as competitive supply goods)',
             'text', None),
            ('e', SHIFTERS, 304,
             'Assume instead that the change was caused by a change in a per-pound tax on chicken-wing producers. '
             'Was the tax raised or cut? Explain.',
             'The tax was cut: a lower tax makes producers more willing to sell, so supply increases. Consistency: '
             'if (a) said supply decreased, "raised" with that reason earns the point.' + REASON_NOTE,
             "Cut. A smaller tax lowers producers' costs, so they supply more at every price.",
             '"Raised." (from a student whose (a) says supply increased)',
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
