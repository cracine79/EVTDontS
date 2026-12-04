"""Chapter 4.1 FRQs: three FRQs, nineteen points; the first graph-builder FRQ

Approved in the "4.1 Taxes — FRQ review" doc (2026-12-04); rubric 3(d) loosened after the owner scored
the grading test answers (deadweight loss earns); 3(b) and 3(e) say which reasons don't count. FRQ 1 (bottled water) is answered on the graph
builder: parts (a)-(f) are graph parts scored by rules, scored from the student's own Supply + Tax curve
(consistency); (g) is typed. FRQ 2 (yoga classes) is typed calculations from a given graph. FRQ 3
(gasoline) is typed concepts. Parts are tagged with the 4.1 topics so scores count toward topic mastery.

Matched by chapter and topic name (ids differ between local and live databases); every step is a
no-op once applied.

Revision ID: c9f2a6d4e8b1
Revises: b7e1c4a9d2f3
Create Date: 2026-12-04
"""
from alembic import op
import sqlalchemy as sa

revision = 'c9f2a6d4e8b1'
down_revision = 'b7e1c4a9d2f3'
branch_labels = None
depends_on = None

CHAPTER = '4.1 Taxes'
SPQ = 'Tax Effects on Supply, Price and Quantity'
REV = 'Revenue, Expenditure and Government Revenue'
SURPLUS = 'Surplus, Deadweight Loss and Efficiency'
INCIDENCE = 'Tax Incidence and Elasticity'

WORK_NOTE = (' Writing the calculation with the numbers (for example 5 × 400 = 2,000) counts as work shown; '
             'dollar signs and labels are not required. A correct number with no work does not earn the point.')
GRAPH_NOTE = ''   # graph parts already show "scored from your graph"

LABELS = {
    'axisY': ['Price', 'Quantity', 'Wage', 'Quantity of labor'],
    'axisX': ['Quantity', 'Price', 'Wage', 'Quantity of labor'],
    'curve': ['Demand', 'Supply', 'Supply + Tax', 'Supply − Subsidy'],
    'price': ['P_E', 'P_consumer', 'P_producer', 'P_C', 'P_F'],
    'qty': ['Q_E', 'Q_T', 'Q_D', 'Q_S'],
}
LABEL_HELP = {
    'P_E': 'equilibrium price', 'P_consumer': 'price consumers pay', 'P_producer': 'price producers receive',
    'P_C': 'price ceiling', 'P_F': 'price floor', 'Q_E': 'equilibrium quantity', 'Q_T': 'quantity after tax',
    'Q_D': 'quantity demanded', 'Q_S': 'quantity supplied',
}

WATER_GRAPH = {
    'x': {'max': 100, 'step': 10},
    'y': {'max': 12, 'step': 1, 'prefix': '$'},
    'curves': [{'id': 'D', 'a': 10, 'b': -0.1}, {'id': 'S', 'a': 4, 'b': 0.05}],
    'labels': LABELS,
    'labelHelp': LABEL_HELP,
    'shades': [
        {'id': 'rev', 'name': 'Tax revenue', 'short': 'revenue', 'color': '--u4'},
        {'id': 'dwl', 'name': 'Deadweight loss', 'short': 'DWL', 'color': '--u3'},
    ],
    'derived': {
        'E0': {'cross': ['D', 'S'], 'desc': 'Original equilibrium, where Demand crosses Supply'},
        'T': {'shiftOf': 'S', 'dir': 'up', 'label': 'Supply + Tax'},
        'E1': {'cross': ['D', 'T'], 'desc': ("After-tax equilibrium, where Demand crosses the student's Supply + Tax "
                                             "(price consumers pay and quantity after the tax)")},
        'PP': {'on': 'S', 'atQ': 'E1', 'desc': 'Original Supply at the after-tax quantity (price producers receive)'},
    },
    'example': {
        'axes': {'x': 'Quantity', 'y': 'Price'},
        'curves': [
            {'id': 'D', 'base': 'D', 'a': 10, 'b': -0.1, 'label': 'Demand'},
            {'id': 'S', 'base': 'S', 'a': 4, 'b': 0.05, 'label': 'Supply'},
            {'id': 'c1', 'of': 'S', 'a': 7, 'b': 0.05, 'label': 'Supply + Tax'},
        ],
        'points': [{'q': 40, 'p': 6}, {'q': 20, 'p': 8}, {'q': 20, 'p': 5}],
        'priceLabels': {'6.00': 'P_E', '8.00': 'P_consumer', '5.00': 'P_producer'},
        'qtyLabels': {'40.00': 'Q_E', '20.00': 'Q_T'},
        'shades': [{'cat': 'rev', 'q': 10, 'p': 5.5}, {'cat': 'rev', 'q': 10, 'p': 7},
                   {'cat': 'dwl', 'q': 25, 'p': 6.5}, {'cat': 'dwl', 'q': 25, 'p': 5.6}],
        'nextId': 2,
    },
}

YOGA_FIGURE = {
    'type': 'graph',
    'x': {'label': 'Quantity of yoga classes', 'max': 1000},
    'y': {'label': 'Price', 'max': 36},
    'alt': ('Market for yoga classes. Demand starts at $30 at a quantity of 0 and slopes down. Supply starts at $5 '
            'and slopes up. Supply + Tax starts at $10, $5 above Supply at every quantity. Before the tax, Demand '
            'and Supply cross at a price of $20 and a quantity of 500 classes. After the tax, Demand and '
            'Supply + Tax cross at a price of $22 and a quantity of 400 classes. At 400 classes, the original '
            'Supply curve is at $17. Price axis labels: $30, $22, $20, $17, $10, $5. Quantity axis labels: 400, 500.'),
    'curves': [
        {'label': 'Demand', 'points': [[0, 30], [1000, 10]], 'color': 'demand'},
        {'label': 'Supply', 'points': [[0, 5], [950, 33.5]], 'color': 'supply'},
        {'label': 'Supply + Tax', 'points': [[0, 10], [760, 32.8]], 'color': 'supply', 'labelAt': [390, 33.5]},
    ],
    'guides': [[[0, 22], [400, 22]], [[0, 20], [500, 20]], [[0, 17], [400, 17]],
               [[400, 0], [400, 22]], [[500, 0], [500, 20]]],
    'yTicks': [[30, '$30'], [22, '$22'], [20, '$20'], [17, '$17'], [10, '$10'], [5, '$5']],
    'xTicks': [[400, '400'], [500, '500']],
}

# Parts: (label, topic, rewatch seconds, prompt, rubric, sample that earns, sample that does not, kind, check)
FRQS = [
    {
        'title': 'Bottled water',
        'stem': 'The market for bottled water is perfectly competitive. The graph shows the market demand and '
                'supply curves for bottled water.',
        'graph': WATER_GRAPH,
        'parts': [
            ('a', SPQ, 389,
             'Label both axes and both curves. Mark the equilibrium price, P_E, and the equilibrium quantity, Q_E.',
             'Axes labeled Price and Quantity; the downward curve labeled Demand and the upward curve labeled '
             'Supply; the equilibrium ($6, 40) marked and labeled P_E and Q_E.' + GRAPH_NOTE,
             'All labels correct, with the point marked where the curves cross.',
             'Curves labeled the wrong way round (the upward curve labeled Demand).',
             'graph', {'type': 'labels', 'axes': {'x': 'Quantity', 'y': 'Price'},
                       'curves': {'D': 'Demand', 'S': 'Supply'}, 'point': 'E0', 'price': 'P_E', 'qty': 'Q_E'}),
            ('b', SPQ, 328,
             'The government places a $3 per-unit tax on sellers of bottled water. Draw the new supply curve and '
             'label it Supply + Tax.',
             'A new curve exactly $3 above Supply at every quantity (it starts at $7), labeled Supply + Tax.' + GRAPH_NOTE,
             'Supply dragged up $3 and labeled Supply + Tax.',
             'Supply shifted down or to the right, or shifted up only $2.',
             'graph', {'type': 'shift', 'curve': 'T', 'by': 3, 'label': 'Supply + Tax', 'baseName': 'Supply',
                       'msgs': {'wrongCurve': 'You shifted demand. The tax is on sellers, so supply shifts. '
                                              'Demand stays put.',
                                'wrongDir': "You shifted supply down (right). A tax raises sellers' costs, so "
                                            'supply shifts up (left).',
                                'ok': 'Supply shifted up by exactly the $3 tax and is labeled Supply + Tax.'}}),
            ('c', SPQ, 416,
             'Mark the price consumers pay, P_consumer, and the new quantity, Q_T.',
             'The point where Demand crosses Supply + Tax is marked, with the price labeled P_consumer ($8) and the '
             'quantity labeled Q_T (20). Scored from your own Supply + Tax curve.' + GRAPH_NOTE,
             '$8 labeled P_consumer and 20 labeled Q_T.',
             '$8 labeled P_producer (mixes up who pays which price).',
             'graph', {'type': 'point', 'point': 'E1', 'price': 'P_consumer', 'qty': 'Q_T',
                       'where': 'where Demand crosses your Supply + Tax',
                       'priceHint': 'Where Demand meets Supply + Tax is the price consumers pay.'}),
            ('d', SPQ, 544,
             'Mark the price producers receive, P_producer.',
             'The point on the original Supply curve at Q_T is marked, with the price labeled P_producer ($5). '
             'Scored from your own Supply + Tax curve.' + GRAPH_NOTE,
             'Drops straight down from the new equilibrium to Supply and labels $5 P_producer.',
             'Labels the old price, $6, as P_producer.',
             'graph', {'type': 'point', 'point': 'PP', 'price': 'P_producer',
                       'where': 'on the original Supply curve, straight below the new equilibrium',
                       'priceHint': 'Producers receive the price on the original Supply curve at the new quantity.'}),
            ('e', REV, 591,
             'Shade the area that represents tax revenue.',
             'The rectangle between P_consumer and P_producer, from 0 to Q_T, shaded as tax revenue. Scored from '
             'your own graph.' + GRAPH_NOTE,
             'Both pieces of the rectangle shaded (above and below $6).',
             'Only the piece above P_E shaded.',
             'graph', {'type': 'shade', 'shade': 'rev',
                       'polygon': [[0, 'PP.p'], ['E1.q', 'PP.p'], ['E1.q', 'E1.p'], [0, 'E1.p']],
                       'where': 'the rectangle between Pconsumer and Pproducer, from 0 out to QT'}),
            ('f', SURPLUS, 770,
             'Shade the area that represents deadweight loss.',
             'The triangle between Demand and Supply, from Q_T to Q_E, shaded as deadweight loss. Scored from your '
             'own graph.' + GRAPH_NOTE,
             'The triangle with its point at the original equilibrium.',
             'Shades the tax revenue rectangle instead.',
             'graph', {'type': 'shade', 'shade': 'dwl',
                       'polygon': [['E1.q', 'E1.p'], ['E0.q', 'E0.p'], ['PP.q', 'PP.p']],
                       'where': 'the triangle between Demand and Supply, from QT out to QE'}),
            ('g', REV, 591,
             "Calculate the government's tax revenue. Show your work.",
             '$60, with tax × Q_T ($3 × 20) shown. Using the quantity before the tax ($3 × 40 = $120) does not '
             'earn the point. Consistency: if the student\'s graph has a different shift or quantity, the tax '
             'per unit on their graph × their Q_T earns the point.' + WORK_NOTE,
             'Tax revenue = $3 × 20 = $60',
             '"$3 × 40 = $120" (used the quantity before the tax)',
             'text', None),
        ],
    },
    {
        'title': 'Yoga classes',
        'stem': 'The graph shows the market for yoga classes, which is perfectly competitive, before and after the '
                'government places a $5 per-class tax on sellers.',
        'figure': YOGA_FIGURE,
        'parts': [
            ('a', SPQ, 544,
             'Identify the price consumers pay and the price producers receive after the tax.',
             'Both prices: consumers pay $22 and producers receive $17. One price alone does not earn the point.',
             'Consumers pay $22 and producers receive $17.',
             '"Consumers pay $22 and producers receive $20." (used the old price)',
             'text', None),
            ('b', REV, 538,
             'Calculate producer revenue after the tax. Show your work.',
             '$6,800, with P_producer × Q_T ($17 × 400) shown. Consistency: the student\'s price from part (a) × '
             '400 earns the point. $22 × 400 = $8,800 is consumer spending and does not earn it.' + WORK_NOTE,
             '$17 × 400 = $6,800',
             '"$22 × 400 = $8,800" (that is consumer spending)',
             'text', None),
            ('c', REV, 591,
             "Calculate the government's tax revenue. Show your work.",
             '$2,000, with tax × Q_T ($5 × 400) shown. Using the quantity before the tax ($5 × 500) does not earn '
             'the point.' + WORK_NOTE,
             '$5 × 400 = $2,000',
             '"$5 × 500 = $2,500" (used the quantity before the tax)',
             'text', None),
            ('d', SURPLUS, 647,
             'Calculate consumer surplus after the tax. Show your work.',
             '$1,600, with ½ × ($30 − $22) × 400 shown. Consumer surplus before the tax ($2,500) does not earn the '
             'point.' + WORK_NOTE,
             '½ × 8 × 400 = $1,600',
             '"½ × ($30 − $20) × 500 = $2,500" (consumer surplus before the tax)',
             'text', None),
            ('e', SURPLUS, 770,
             'Calculate the deadweight loss caused by the tax. Show your work.',
             '$250, with ½ × ($22 − $17) × (500 − 400) shown. Leaving out the ½ ($500) does not earn the '
             'point.' + WORK_NOTE,
             '½ × 5 × 100 = $250',
             '"$5 × 100 = $500" (left out the ½)',
             'text', None),
            ('f', INCIDENCE, 919,
             'Calculate the percentage of the tax paid by consumers. Show your work.',
             '40%, with ($22 − $20) ÷ $5 shown. "2/5" also earns. "$2 of the $5 tax" with no percentage or '
             'fraction does not earn the point, because the part asks for a percentage. Consistency: follows '
             'from the student\'s prices in part (a).' + WORK_NOTE,
             'Consumers pay $2 of the $5 tax, so $2 ÷ $5 = 40%.',
             '"$2 ÷ $22 = 9%" (wrong base)',
             'text', None),
            ('g', INCIDENCE, 1014,
             'Based on your answer to part (f), is demand or supply more price inelastic? Explain.',
             'Supply is more inelastic, because producers pay the larger share of the tax (60%), and the more '
             'inelastic side pays more of the tax. Consistency: if part (f) gave consumers more than 50%, '
             '"demand is more inelastic" with that reason earns the point.',
             'Supply. Producers pay 60% of the tax, and the more inelastic side pays more.',
             '"Demand, because consumers have to pay the higher price."',
             'text', None),
        ],
    },
    {
        'title': 'Gasoline',
        'stem': 'A state government places a $0.50 per-gallon tax on sellers of gasoline. Demand for gasoline is '
                'relatively price inelastic, and supply of gasoline is relatively price elastic.',
        'parts': [
            ('a', SPQ, 424,
             'What happens to the equilibrium price and the equilibrium quantity of gasoline?',
             'Both: the price increases and the quantity decreases.',
             'The price of gasoline rises and the quantity sold falls.',
             '"The price rises by $0.50." (no quantity, and the price claim is wrong)',
             'text', None),
            ('b', INCIDENCE, 867,
             'Will the price consumers pay rise by more than $0.50, less than $0.50, or exactly $0.50? Explain.',
             'Less than $0.50, because producers pay part of the tax (the price producers receive falls). The reason '
             'must say producers bear part of the tax. "Because demand is inelastic" alone does not earn the point: '
             'it explains who pays more, not why consumers pay less than the full tax.',
             "Less than $0.50. Part of the tax comes out of the price producers receive, so consumers don't pay "
             'all of it.',
             '"Exactly $0.50, because sellers pass the tax on to buyers."',
             'text', None),
            ('c', INCIDENCE, 1014,
             'Will consumers or producers pay the larger share of the tax? Explain using price elasticity.',
             'Consumers, because demand is more inelastic than supply (PED is less than PES). A reason without '
             'comparing the elasticities ("people need gas") does not earn the point.',
             'Consumers. Demand is more inelastic than supply, and the more inelastic side pays more of the tax.',
             '"Consumers, because people need gas to get to work." (no elasticity comparison)',
             'text', None),
            ('d', SURPLUS, 839,
             'At the quantity sold after the tax, compare marginal benefit and marginal cost. Is the gasoline '
             'market allocatively efficient?',
             'Marginal benefit is greater than marginal cost, so the market is not allocatively efficient (too '
             'little is produced). "Not allocatively efficient because the tax creates deadweight loss" also earns '
             'the point. Saying only that the tax is inefficient, with no MB and MC comparison and no deadweight '
             'loss, does not earn the point.',
             'MB > MC at the new quantity, so it is not allocatively efficient. There is an underallocation of '
             'resources.',
             '"It is not efficient because there is a tax." (no MB and MC comparison)',
             'text', None),
            ('e', INCIDENCE, 441,
             'Now assume instead that demand for gasoline is perfectly inelastic. After the tax, what happens to '
             'the equilibrium quantity of gasoline? Explain.',
             'The quantity stays the same, because consumers buy the same amount at any price (the price rises by '
             'the full tax). The part says "Explain": "quantity doesn\'t change" with no reason does not earn the '
             'point.',
             "Quantity doesn't change. With perfectly inelastic demand, buyers keep buying the same amount, so the "
             'price rises by the full $0.50.',
             '"Quantity falls, because supply shifts up."',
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
