"""Chapter 2.1a FRQs: three FRQs, fifteen points

Approved in the "Chapter 2.1a FRQ Review" doc (2026-12-05), every open question kept as drafted. After the
grading test the owner tightened 2(a) (must name substitutes) and 2(c) (must name a normal good), and 3(a)/3(b)
spell out that a bare difference or two quantities with no subtraction do not earn. FRQ 1 (smoothies)
is on the graph builder with a demand curve only (the video never draws supply): students label D_1 and the point at
$6, shift demand right by any amount (the video gives no size), and mark Q_2 on their own D_2 at the same price; (d)
is typed. FRQ 2 (lattes) is typed, one part per demand shifter. FRQ 3 (e-bikes) is typed from a before/after demand
table. Parts are tagged with the 2.1a topics so scores count toward topic mastery.

Matched by chapter and topic name (ids differ between local and live databases); every step is a
no-op once applied.

Revision ID: e4b7c1a9f3d6
Revises: d2a8f4c6e1b7
Create Date: 2026-12-05
"""
from alembic import op
import sqlalchemy as sa

revision = 'e4b7c1a9f3d6'
down_revision = 'd2a8f4c6e1b7'
branch_labels = None
depends_on = None

CHAPTER = '2.1a Non-Price Determinants of Demand'
SHIFTERS = 'The Demand Shifters'
CHANGE = 'Change in Demand vs Change in Quantity Demanded'

WORK_NOTE = (' Writing the calculation with the numbers (for example 1,200 − 800 = 400) counts as work shown; '
             'labels are not required. A correct number with no work does not earn the point.')
REASON_NOTE = ' The direction and the reason are both needed; a direction with no reason does not earn the point.'
QD_NOTE = (' The answer must be about demand: saying quantity demanded increases or decreases does not earn the '
           'point, because a non-price determinant shifts demand rather than moving along it.')

# Demand P = 10 − 0.1Q. At $6, quantity demanded is 40. Any upward (rightward) shift of D_1 earns (b); (c) is read
# from the student's own D_2 at $6 (40 + 10 × the shift in dollars).
SMOOTHIE_GRAPH = {
    'x': {'max': 100, 'step': 10},
    'y': {'max': 12, 'step': 1, 'prefix': '$'},
    'curves': [{'id': 'D', 'a': 10, 'b': -0.1}],
    'labels': {
        'axisY': ['Price', 'Quantity'],
        'axisX': ['Quantity', 'Price'],
        'curve': ['D_1', 'D_2', 'S'],
        'price': ['P_1'],
        'qty': ['Q_1', 'Q_2'],
    },
    'labelHelp': {'P_1': 'the current price', 'Q_1': 'quantity demanded on D1', 'Q_2': 'quantity demanded on D2',
                  'S': 'supply'},
    'shades': [],
    'derived': {
        'A': {'on': 'D', 'atP': 6, 'desc': 'D1 at the $6 price'},
        'D2': {'shiftOf': 'D', 'dir': 'up', 'label': 'D_2'},
        'B': {'on': 'D2', 'atP': 6, 'desc': "The student's D2 at the $6 price"},
    },
    'example': {
        'axes': {'x': 'Quantity', 'y': 'Price'},
        'curves': [
            {'id': 'D', 'base': 'D', 'a': 10, 'b': -0.1, 'label': 'D_1'},
            {'id': 'c1', 'of': 'D', 'a': 12, 'b': -0.1, 'label': 'D_2'},
        ],
        'points': [{'q': 40, 'p': 6}, {'q': 60, 'p': 6}],
        'priceLabels': {'6.00': 'P_1'},
        'qtyLabels': {'40.00': 'Q_1', '60.00': 'Q_2'},
        'shades': [],
        'nextId': 2,
    },
}

EBIKE_TABLE = {
    'type': 'table',
    'caption': 'Monthly demand for e-bikes',
    'columns': ['Price per e-bike', 'Quantity demanded before', 'Quantity demanded after'],
    'rows': [['$1,500', '400', '700'],
             ['$1,000', '800', '1,100'],
             ['$500', '1,200', '1,500']],
}

# Parts: (label, topic, rewatch seconds, prompt, rubric, sample that earns, sample that does not, kind, check)
FRQS = [
    {
        'title': 'Smoothies',
        'stem': 'The graph shows the weekly demand for smoothies at a juice bar. The price of a smoothie is $6.',
        'graph': SMOOTHIE_GRAPH,
        'parts': [
            ('a', CHANGE, 247,
             'Label both axes and the demand curve D_1. Mark the point on D_1 at the current price, and label the '
             'price P_1 and the quantity Q_1.',
             'Axes labeled Price and Quantity; the curve labeled D_1; the point on D_1 at $6 marked, with $6 labeled '
             'P_1 and 40 labeled Q_1.',
             'All labels in place, with the point marked at 40 smoothies and $6.',
             'Q_1 placed at a quantity other than 40, or the curve labeled S.',
             'graph', {'type': 'labels', 'axes': {'x': 'Quantity', 'y': 'Price'}, 'curves': {'D': 'D_1'},
                       'point': 'A', 'price': 'P_1', 'qty': 'Q_1', 'where': 'on the demand curve at $6'}),
            ('b', CHANGE, 247,
             'A popular fitness app starts recommending a smoothie after every workout. Show the effect on the '
             'graph, and label the new curve D_2.',
             'Demand shifted to the right (up) by any amount, with the new curve labeled D_2.',
             'Any rightward shift of the demand curve, labeled D_2.',
             'Shifted to the left, or a new point slid down along D_1 with no new curve.',
             'graph', {'type': 'shift', 'curve': 'D2', 'label': 'D_2', 'baseName': 'D_1',
                       'msgs': {'wrongDir': 'The app makes people want more smoothies at every price, so demand '
                                            'increases: shift D<sub>1</sub> to the right.',
                                'ok': 'Demand shifted right and labeled D<sub>2</sub>.'}}),
            ('c', CHANGE, 265,
             'The price stays at $6. Mark the point on D_2 at the price P_1, and label the new quantity Q_2.',
             'The point on the student\'s own D_2 at $6 marked, with that quantity labeled Q_2.',
             'A point on D_2 at $6, with Q_2 below it.',
             'A point on D_1, or on D_2 at a different price.',
             'graph', {'type': 'point', 'point': 'B', 'qty': 'Q_2', 'where': 'on the new demand curve at $6'}),
            ('d', SHIFTERS, 483,
             'Identify the non-price determinant of demand that changed in (b).',
             'Consumer preferences (tastes). Saying that people want smoothies more, or like them more, earns the '
             'point. Naming income, the price of smoothies, or "advertising" alone does not earn it.',
             'Consumer preference: the app makes people want smoothies more.',
             '"The price of smoothies"',
             'text', None),
        ],
    },
    {
        'title': 'Lattes',
        'stem': 'A coffee shop in a college town sells lattes. Students often buy a muffin with their latte, and many '
                'students drink tea instead of lattes. Lattes are a normal good for the students. Each part below '
                'describes a separate change; assume nothing else changes.',
        'parts': [
            ('a', SHIFTERS, 611,
             'The price of tea rises. What happens to the demand for lattes? Explain.',
             'Demand for lattes increases, because tea and lattes are substitutes: students buy less tea and switch '
             'to lattes. The reason must name them as substitutes; describing the switch alone ("people buy less tea '
             'and more lattes") does not earn the point. Saying only that the quantity demanded of lattes increases '
             'does not earn it either, because a change in the price of a related good shifts demand.' + REASON_NOTE,
             'Increases. Tea and lattes are substitutes, so when tea costs more students buy lattes instead.',
             '"Quantity demanded of lattes increases."',
             'text', None),
            ('b', SHIFTERS, 686,
             'The price of muffins falls. What happens to the demand for lattes? Explain.',
             'Demand for lattes increases, because muffins and lattes are complements: students buy more muffins, '
             'and more lattes with them.' + REASON_NOTE + QD_NOTE,
             "Increases. They're complements, so cheaper muffins mean more muffin-and-latte orders.",
             '"Decreases, because muffins are a substitute."',
             'text', None),
            ('c', SHIFTERS, 539,
             "Students' incomes fall. What happens to the demand for lattes? Explain.",
             'Demand for lattes decreases, because lattes are a normal good (when income falls, demand for a normal '
             'good falls). The reason must name lattes as a normal good; "students have less money to spend" alone '
             'does not earn the point.' + REASON_NOTE + QD_NOTE,
             'Decreases, since lattes are a normal good and students have less money.',
             '"Decreases." (no reason)',
             'text', None),
            ('d', SHIFTERS, 555,
             "When students' incomes fall, the demand for instant coffee increases. Identify the type of good instant "
             'coffee is for the students.',
             'An inferior good.',
             'An inferior good',
             '"A normal good"',
             'text', None),
            ('e', SHIFTERS, 736,
             'The coffee shop announces that latte prices will rise next month. What happens to the demand for '
             'lattes this month? Explain.',
             'Demand increases this month, because students buy lattes now, before the price rises.' + REASON_NOTE + QD_NOTE,
             "Increases. Students buy lattes now while they're cheaper.",
             '"Decreases, because lattes will be more expensive."',
             'text', None),
            ('f', SHIFTERS, 791,
             'A new dorm opens and 2,000 more students move to town. What happens to the demand for lattes? Explain.',
             'Demand increases, because there are more buyers (the population grew).' + REASON_NOTE + QD_NOTE,
             'Increases, because there are more people to buy lattes.',
             '"Increases." (no reason)',
             'text', None),
        ],
    },
    {
        'title': 'E-bikes',
        'stem': 'The table shows the monthly demand for e-bikes in a city before and after one change in the market.',
        'figure': EBIKE_TABLE,
        'parts': [
            ('a', CHANGE, 265,
             'Did the demand for e-bikes increase or decrease? Explain, using numbers from the table.',
             'Demand increased, because quantity demanded is greater at every price, citing at least one price with '
             'both its before and after quantities (for example 800 to 1,100 at $1,000). "More people want e-bikes" '
             'with no numbers from the table does not earn the point, and neither does a difference alone with no '
             'price and quantities ("300 higher at every price").',
             "Increased. At $1,000, people now want 1,100 instead of 800, and it's higher at every price.",
             '"Increased, because people want more e-bikes." (no numbers)',
             'text', None),
            ('b', CHANGE, 363,
             'Before the change, the price falls from $1,000 to $500. Calculate the change in quantity demanded. Show '
             'your work.',
             'Quantity demanded increases by 400: 1,200 − 800 = 400. The answer must say it rises (or write +400); '
             '"400" with no direction does not earn the point. Using the after column (1,500 − 1,100) does not earn '
             'it, even though it also gives 400. The subtraction must be shown: giving the two quantities with no '
             'calculation ("it rises from 800 to 1,200") does not earn it.' + WORK_NOTE,
             '1,200 − 800 = 400, so it rises by 400.',
             '"400" (no work and no direction)',
             'text', None),
            ('c', CHANGE, 394,
             'Is the change in (b) a change in demand or a change in quantity demanded? Explain.',
             'A change in quantity demanded, because only the price of e-bikes changed, so buyers move along the same '
             'demand curve and demand does not shift. The name and the reason are both needed.',
             'Quantity demanded. The price of e-bikes changed, which moves along the curve instead of shifting it.',
             '"Demand increased, because people buy more when it\'s cheaper."',
             'text', None),
            ('d', SHIFTERS, 686,
             'Assume the change in the table was caused by a change in the price of bike helmets, a complement to '
             'e-bikes. Did the price of helmets rise or fall? Explain.',
             'The price of helmets fell: cheaper helmets mean people buy more helmets, and more e-bikes with them, '
             'so the demand for e-bikes increases. Consistency: if (a) said demand decreased, "rose" with the '
             'complement reason earns the point.' + REASON_NOTE,
             'Fell. Helmets and e-bikes go together, so cheaper helmets raise the demand for e-bikes.',
             '"Rose, because people would buy e-bikes instead." (treats them as substitutes)',
             'text', None),
            ('e', SHIFTERS, 539,
             "Assume instead that the change was caused by a rise in consumers' incomes. Identify whether e-bikes are "
             'a normal good or an inferior good, and explain.',
             'A normal good, because demand rose when income rose. The name and the reason are both needed. '
             'Consistency: if (a) said demand decreased, "inferior, because demand fell when income rose" earns the '
             'point.',
             'Normal good. Income went up and so did demand.',
             '"Inferior good" (from a student whose (a) says demand increased)',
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
