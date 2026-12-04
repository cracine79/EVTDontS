"""Chapter 4.2 FRQs: three FRQs, eighteen points

Approved as drafted in the "4.2 Subsidies — FRQ review" doc (2026-12-04). FRQ 1 (apples) is answered on the
graph builder: parts (a)-(f) are graph parts scored by rules, scored from the student's own Supply − Subsidy
curve (consistency); (g) is typed. FRQ 2 (cotton) is typed calculations from a given graph. FRQ 3 (peanuts)
is typed concepts. Parts are tagged with the 4.2 topics so scores count toward topic mastery.

Matched by chapter and topic name (ids differ between local and live databases); every step is a
no-op once applied.

Revision ID: d1e5a8c2f7b4
Revises: c9f2a6d4e8b1
Create Date: 2026-12-04
"""
from alembic import op
import sqlalchemy as sa

revision = 'd1e5a8c2f7b4'
down_revision = 'c9f2a6d4e8b1'
branch_labels = None
depends_on = None

CHAPTER = '4.2 Subsidies'
SPQ = 'Subsidy Effects on Supply, Price and Quantity'
SURPLUS = 'Surplus, Deadweight Loss and Efficiency'
CPG = 'Consumers, Producers and Government'

WORK_NOTE = (' Writing the calculation with the numbers (for example 6 × 1,200 = 7,200) counts as work shown; '
             'dollar signs and labels are not required. A correct number with no work does not earn the point.')

LABELS = {
    'axisY': ['Price', 'Quantity', 'Wage', 'Quantity of labor'],
    'axisX': ['Quantity', 'Price', 'Wage', 'Quantity of labor'],
    'curve': ['Demand', 'Supply', 'Supply + Tax', 'Supply − Subsidy'],
    'price': ['P_E', 'P_consumer', 'P_producer', 'P_C', 'P_F'],
    'qty': ['Q_E', 'Q_sub', 'Q_T', 'Q_D', 'Q_S'],
}
LABEL_HELP = {
    'P_E': 'equilibrium price', 'P_consumer': 'price consumers pay', 'P_producer': 'price producers receive',
    'P_C': 'price ceiling', 'P_F': 'price floor', 'Q_E': 'equilibrium quantity',
    'Q_sub': 'quantity after the subsidy', 'Q_T': 'quantity after tax',
    'Q_D': 'quantity demanded', 'Q_S': 'quantity supplied',
}

# Demand P = 14 − 0.2Q, Supply P = 2 + 0.1Q. $3 subsidy: Supply − Subsidy P = −1 + 0.1Q.
# Before: $6, 40. After: consumers pay $4, quantity 50, producers receive $7. Demand is steep so its label
# sits clear of the two supply labels at the right edge.
APPLE_GRAPH = {
    'x': {'max': 80, 'step': 10},
    'y': {'max': 15, 'step': 1, 'prefix': '$'},
    'curves': [{'id': 'D', 'a': 14, 'b': -0.2}, {'id': 'S', 'a': 2, 'b': 0.1}],
    'labels': LABELS,
    'labelHelp': LABEL_HELP,
    'shades': [
        {'id': 'cost', 'name': 'Cost of the subsidy', 'short': 'cost of subsidy', 'color': '--u4'},
        {'id': 'dwl', 'name': 'Deadweight loss', 'short': 'DWL', 'color': '--u3'},
    ],
    'derived': {
        'E0': {'cross': ['D', 'S'], 'desc': 'Original equilibrium, where Demand crosses Supply'},
        'B': {'shiftOf': 'S', 'dir': 'down', 'label': 'Supply − Subsidy'},
        'E1': {'cross': ['D', 'B'], 'desc': ("After-subsidy equilibrium, where Demand crosses the student's "
                                             "Supply − Subsidy (price consumers pay and quantity after the subsidy)")},
        'PP': {'on': 'S', 'atQ': 'E1', 'desc': 'Original Supply at the after-subsidy quantity (price producers receive)'},
    },
    'example': {
        'axes': {'x': 'Quantity', 'y': 'Price'},
        'curves': [
            {'id': 'D', 'base': 'D', 'a': 14, 'b': -0.2, 'label': 'Demand'},
            {'id': 'S', 'base': 'S', 'a': 2, 'b': 0.1, 'label': 'Supply'},
            {'id': 'c1', 'of': 'S', 'a': -1, 'b': 0.1, 'label': 'Supply − Subsidy'},
        ],
        'points': [{'q': 40, 'p': 6}, {'q': 50, 'p': 4}, {'q': 50, 'p': 7}],
        'priceLabels': {'6.00': 'P_E', '4.00': 'P_consumer', '7.00': 'P_producer'},
        'qtyLabels': {'40.00': 'Q_E', '50.00': 'Q_sub'},
        'shades': [{'cat': 'cost', 'q': 5, 'p': 6.5}, {'cat': 'cost', 'q': 5, 'p': 5},
                   {'cat': 'cost', 'q': 30, 'p': 4.5}, {'cat': 'cost', 'q': 45, 'p': 6.8},
                   {'cat': 'cost', 'q': 43, 'p': 4.3}, {'cat': 'dwl', 'q': 47, 'p': 5.5}],
        'nextId': 2,
    },
}

COTTON_FIGURE = {
    'type': 'graph',
    'x': {'label': 'Quantity of cotton (bales)', 'max': 1400},
    'y': {'label': 'Price', 'max': 44},
    'alt': ('Market for cotton. Demand starts at $40 at a quantity of 0 and slopes down. Supply starts at $10 and '
            'slopes up. Supply − Subsidy starts at $4, $6 below Supply at every quantity. Before the subsidy, '
            'Demand and Supply cross at a price of $20 and a quantity of 1,000 bales. After the subsidy, Demand '
            'and Supply − Subsidy cross at a price of $16 and a quantity of 1,200 bales. At 1,200 bales, the '
            'original Supply curve is at $22. Price axis labels: $40, $22, $20, $16, $10, $4. Quantity axis '
            'labels: 1,000, 1,200.'),
    'curves': [
        {'label': 'Demand', 'points': [[0, 40], [1400, 12]], 'color': 'demand'},
        {'label': 'Supply', 'points': [[0, 10], [1250, 22.5]], 'color': 'supply'},
        {'label': 'Supply − Subsidy', 'points': [[0, 4], [1250, 16.5]], 'color': 'supply', 'labelAt': [400, 5]},
    ],
    'guides': [[[0, 22], [1200, 22]], [[0, 20], [1000, 20]], [[0, 16], [1200, 16]],
               [[1000, 0], [1000, 20]], [[1200, 0], [1200, 22]]],
    'yTicks': [[40, '$40'], [22, '$22'], [20, '$20'], [16, '$16'], [10, '$10'], [4, '$4']],
    'xTicks': [[1000, '1,000'], [1200, '1,200']],
}

# Parts: (label, topic, rewatch seconds, prompt, rubric, sample that earns, sample that does not, kind, check)
FRQS = [
    {
        'title': 'Apples',
        'stem': 'The market for apples is perfectly competitive. The graph shows the market demand and supply '
                'curves for apples.',
        'graph': APPLE_GRAPH,
        'parts': [
            ('a', SPQ, 376,
             'Label both axes and both curves. Mark the equilibrium price, P_E, and the equilibrium quantity, Q_E.',
             'Axes labeled Price and Quantity; the downward curve labeled Demand and the upward curve labeled '
             'Supply; the equilibrium ($6, 40) marked and labeled P_E and Q_E.',
             'All labels correct, with the point marked where the curves cross.',
             'Curves labeled the wrong way round (the upward curve labeled Demand).',
             'graph', {'type': 'labels', 'axes': {'x': 'Quantity', 'y': 'Price'},
                       'curves': {'D': 'Demand', 'S': 'Supply'}, 'point': 'E0', 'price': 'P_E', 'qty': 'Q_E'}),
            ('b', SPQ, 335,
             'The government grants a $3 per-unit subsidy to producers of apples. Draw the new supply curve and '
             'label it Supply − Subsidy.',
             'A new curve exactly $3 below Supply at every quantity (it meets the quantity axis at 10), labeled Supply − Subsidy.',
             'Supply dragged down $3 and labeled Supply − Subsidy.',
             'Supply shifted up or to the left, or shifted down only $2.',
             'graph', {'type': 'shift', 'curve': 'B', 'by': 3, 'label': 'Supply − Subsidy', 'baseName': 'Supply',
                       'msgs': {'wrongCurve': 'You shifted demand. The subsidy goes to producers, so supply shifts. '
                                              'Demand stays put.',
                                'wrongDir': "You shifted supply up (left). A subsidy lowers producers' costs, so "
                                            'supply shifts down (right).',
                                'ok': 'Supply shifted down by exactly the $3 subsidy and is labeled Supply − Subsidy.'}}),
            ('c', SPQ, 424,
             'Mark the price consumers pay, P_consumer, and the new quantity, Q_sub.',
             'The point where Demand crosses Supply − Subsidy is marked, with the price labeled P_consumer ($4) '
             'and the quantity labeled Q_sub (50). Scored from your own Supply − Subsidy curve.',
             '$4 labeled P_consumer and 50 labeled Q_sub.',
             '$4 labeled P_producer (mixes up who gets which price).',
             'graph', {'type': 'point', 'point': 'E1', 'price': 'P_consumer', 'qty': 'Q_sub',
                       'where': 'where Demand crosses your Supply − Subsidy',
                       'priceHint': 'Where Demand meets Supply − Subsidy is the price consumers pay.'}),
            ('d', CPG, 528,
             'Mark the price producers receive, P_producer.',
             'The point on the original Supply curve at Q_sub is marked, with the price labeled P_producer ($7). '
             'Scored from your own Supply − Subsidy curve.',
             'Goes straight up from the new equilibrium to Supply and labels $7 P_producer.',
             'Labels the market price, $4, as P_producer.',
             'graph', {'type': 'point', 'point': 'PP', 'price': 'P_producer',
                       'where': 'on the original Supply curve, straight above the new equilibrium',
                       'priceHint': 'Producers receive the price consumers pay plus the subsidy: the original '
                                    'Supply curve at the new quantity.'}),
            ('e', CPG, 587,
             'Shade the area that represents the cost of the subsidy to the government.',
             'The rectangle between P_producer and P_consumer, from 0 to Q_sub, shaded as the cost of the '
             'subsidy. Scored from your own graph.',
             'Every piece of the rectangle shaded (it is cut by both curves).',
             'Only the piece between P_E and P_consumer shaded.',
             'graph', {'type': 'shade', 'shade': 'cost',
                       'polygon': [[0, 'E1.p'], ['E1.q', 'E1.p'], ['E1.q', 'PP.p'], [0, 'PP.p']],
                       'where': 'the rectangle between Pproducer and Pconsumer, from 0 out to Qsub'}),
            ('f', SURPLUS, 841,
             'Shade the area that represents deadweight loss.',
             'The triangle between Supply and Demand, from Q_E to Q_sub, shaded as deadweight loss. Scored from '
             'your own graph.',
             'The small triangle pointing back to the original equilibrium.',
             'Shades the area between the two supply curves.',
             'graph', {'type': 'shade', 'shade': 'dwl',
                       'polygon': [['E0.q', 'E0.p'], ['PP.q', 'PP.p'], ['E1.q', 'E1.p']],
                       'where': 'the triangle between Supply and Demand, from QE out to Qsub'}),
            ('g', CPG, 587,
             'Calculate the cost of the subsidy to the government. Show your work.',
             '$150, with subsidy × Q_sub ($3 × 50) shown. Using the quantity before the subsidy ($3 × 40 = $120) '
             "does not earn the point. Consistency: if the student's graph has a different shift or quantity, the "
             'subsidy per unit on their graph × their Q_sub earns the point.' + WORK_NOTE,
             'Cost = $3 × 50 = $150',
             '"$3 × 40 = $120" (used the quantity before the subsidy)',
             'text', None),
        ],
    },
    {
        'title': 'Cotton',
        'stem': 'The graph shows the market for cotton, which is perfectly competitive, before and after the '
                'government grants a $6 per-bale subsidy to producers.',
        'figure': COTTON_FIGURE,
        'parts': [
            ('a', CPG, 528,
             'Identify the price consumers pay and the price producers receive after the subsidy.',
             'Both prices: consumers pay $16 and producers receive $22. One price alone does not earn the point.',
             'Consumers pay $16 and producers receive $22.',
             '"Consumers pay $16 and producers receive $16." (forgot the subsidy)',
             'text', None),
            ('b', CPG, 548,
             'Calculate producer revenue after the subsidy. Show your work.',
             "$26,400, with P_producer × Q_sub ($22 × 1,200) shown. Consistency: the student's producer price "
             'from part (a) × 1,200 earns the point. $16 × 1,200 = $19,200 is consumer spending and does not '
             'earn it.' + WORK_NOTE,
             '$22 × 1,200 = $26,400',
             '"$16 × 1,200 = $19,200" (that is consumer spending)',
             'text', None),
            ('c', CPG, 587,
             'Calculate the cost of the subsidy to the government. Show your work.',
             '$7,200, with subsidy × Q_sub ($6 × 1,200) shown. Using the quantity before the subsidy '
             '($6 × 1,000) does not earn the point.' + WORK_NOTE,
             '$6 × 1,200 = $7,200',
             '"$6 × 1,000 = $6,000" (used the quantity before the subsidy)',
             'text', None),
            ('d', SURPLUS, 646,
             'Calculate the change in consumer surplus caused by the subsidy. Show your work.',
             'An increase of $4,400, with both surpluses shown: ½ × ($40 − $20) × 1,000 = $10,000 before and '
             '½ × ($40 − $16) × 1,200 = $14,400 after. Consumer surplus after the subsidy alone ($14,400) does '
             'not earn the point, because the part asks for the change.' + WORK_NOTE,
             '$14,400 − $10,000 = $4,400 increase',
             '"½ × 24 × 1,200 = $14,400" (consumer surplus after, not the change)',
             'text', None),
            ('e', SURPLUS, 768,
             'Calculate the deadweight loss caused by the subsidy. Show your work.',
             '$600, with ½ × ($22 − $16) × (1,200 − 1,000) shown. The cost of the subsidy minus the gains in '
             'consumer and producer surplus ($7,200 − $4,400 − $2,200 = $600) also earns the point. Leaving out '
             'the ½ ($1,200) does not earn the point.' + WORK_NOTE,
             '½ × 6 × 200 = $600',
             '"$6 × 200 = $1,200" (left out the ½)',
             'text', None),
            ('f', CPG, 478,
             'Calculate the change in consumer expenditure caused by the subsidy. Show your work.',
             'A decrease of $800, with $20 × 1,000 = $20,000 before and $16 × 1,200 = $19,200 after shown. The '
             'answer must say spending falls (or write −$800); "$800" with no direction does not earn the '
             'point.' + WORK_NOTE,
             '$19,200 − $20,000 = −$800, so spending falls by $800.',
             '"$800" with no direction, or "$22 × 1,200 = $26,400" (that is producer revenue)',
             'text', None),
        ],
    },
    {
        'title': 'Peanuts',
        'stem': 'The market for peanuts is perfectly competitive, and there are no externalities. The government '
                'grants a $0.40 per-pound subsidy to peanut farmers.',
        'parts': [
            ('a', SPQ, 335,
             'Describe how the subsidy affects the supply curve for peanuts. Be specific about the size of the '
             'change.',
             'Supply shifts down by $0.40 at every quantity: both the direction and the $0.40 amount. "Shifts '
             'down (or right) by the amount of the subsidy" earns. "Supply increases" or "shifts right" with no '
             'amount does not earn the point.',
             'Supply shifts down by $0.40 per pound at every quantity.',
             '"Supply increases." (no amount)',
             'text', None),
            ('b', SPQ, 432,
             'What happens to the equilibrium price and the equilibrium quantity of peanuts?',
             'Both: the price decreases and the quantity increases.',
             'The price of peanuts falls and the quantity sold rises.',
             '"The price falls by $0.40." (no quantity, and the price claim is wrong)',
             'text', None),
            ('c', CPG, 518,
             'After the subsidy, is the price peanut farmers receive higher than, lower than, or equal to the '
             'original equilibrium price? Explain.',
             'Higher, because farmers receive the price consumers pay plus the $0.40 subsidy from the government. '
             '"Higher" with no reason does not earn the point.',
             'Higher. Farmers get the market price from buyers plus $0.40 from the government.',
             '"Lower, because the market price falls." (forgot the subsidy)',
             'text', None),
            ('d', SURPLUS, 781,
             'Is the cost of the subsidy to the government greater than, less than, or equal to the total gain in '
             'consumer surplus and producer surplus? Explain.',
             'Greater, and the difference is deadweight loss (a loss of social surplus). "Greater" with no '
             'mention of deadweight loss or lost social surplus does not earn the point.',
             'Greater. The government pays more than consumers and producers gain, and the extra is deadweight '
             'loss.',
             '"Equal, because the money goes to consumers and producers."',
             'text', None),
            ('e', SURPLUS, 925,
             'At the quantity sold after the subsidy, compare marginal benefit and marginal cost. Is the peanut '
             'market allocatively efficient?',
             'Marginal cost is greater than marginal benefit, so the market is not allocatively efficient (too '
             'much is produced). "Not efficient because there is an overallocation of resources" also earns the '
             'point. "Not efficient" with no MB and MC comparison and no overallocation does not earn the point.',
             'MC > MB at the new quantity, so it is not allocatively efficient. Too many peanuts are produced.',
             '"It is not efficient because the government is paying."',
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
