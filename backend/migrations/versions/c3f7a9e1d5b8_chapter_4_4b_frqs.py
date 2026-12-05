"""Chapter 4.4b FRQs: three FRQs, eighteen points

Approved in the "4.4b Agricultural Price Floors FRQ Review" doc (2026-12-04), with FRQ 2's deadweight loss part
dropped and government spending in FRQ 1 typed rather than shaded (one shade per piece; the spending rectangle
overlaps producer surplus). FRQ 1 (peanuts) is answered on the graph builder with no curve shift: students mark where
the $12 price floor meets Demand and Supply and shade consumer surplus and producer surplus (out to Q_S, because the
government buys the surplus); (d) and (e) are typed. FRQ 2 (rice) is typed calculations from a given graph. FRQ 3
(milk) is typed concepts. Parts are tagged with the 4.4b topics so scores count toward topic mastery.

Matched by chapter and topic name (ids differ between local and live databases); every step is a
no-op once applied.

Revision ID: c3f7a9e1d5b8
Revises: b8e4d2f6a1c3
Create Date: 2026-12-04
"""
from alembic import op
import sqlalchemy as sa

revision = 'c3f7a9e1d5b8'
down_revision = 'b8e4d2f6a1c3'
branch_labels = None
depends_on = None

CHAPTER = '4.4b Agricultural Price Floors'
SURP = 'Surpluses and Government Purchases'
STAKE = 'Stakeholders, Deadweight Loss and Efficiency'

WORK_NOTE = (' Writing the calculation with the numbers (for example 100 − 40 = 60) counts as work shown; '
             'dollar signs and labels are not required. A correct number with no work does not earn the point.')

LABELS = {
    'axisY': ['Price', 'Quantity', 'Wage', 'Quantity of labor'],
    'axisX': ['Quantity', 'Price', 'Wage', 'Quantity of labor'],
    'curve': ['Demand', 'Supply', 'Supply + Tax', 'Supply − Subsidy'],
    'price': ['P_E', 'P_C', 'P_F', 'P_consumer', 'P_producer'],
    'qty': ['Q_E', 'Q_D', 'Q_S', 'Q_T', 'Q_sub'],
}
LABEL_HELP = {
    'P_E': 'equilibrium price', 'P_consumer': 'price consumers pay', 'P_producer': 'price producers receive',
    'P_C': 'price ceiling', 'P_F': 'price floor', 'Q_E': 'equilibrium quantity',
    'Q_sub': 'quantity after the subsidy', 'Q_T': 'quantity after tax',
    'Q_D': 'quantity demanded', 'Q_S': 'quantity supplied',
}

# Demand P = 16 − 0.1Q, Supply P = 2 + 0.1Q: equilibrium $9, 70. Floor $12: Q_D 40, Q_S 100; surplus 60,
# government spending $720. CS 245 -> 80, PS (government buys the surplus) 245 -> 500, DWL 630.
PEANUT_GRAPH = {
    'x': {'max': 120, 'step': 10},
    'y': {'max': 16, 'step': 1, 'prefix': '$'},
    'curves': [{'id': 'D', 'a': 16, 'b': -0.1}, {'id': 'S', 'a': 2, 'b': 0.1}],
    'labels': LABELS,
    'labelHelp': LABEL_HELP,
    'noShift': True,
    'shades': [
        {'id': 'cs', 'name': 'Consumer surplus', 'short': 'consumer surplus', 'color': '--u2'},
        {'id': 'ps', 'name': 'Producer surplus', 'short': 'producer surplus', 'color': '--u4'},
    ],
    'derived': {
        'E0': {'cross': ['D', 'S'], 'desc': 'Equilibrium, where Demand crosses Supply'},
        'QD': {'on': 'D', 'atP': 12, 'desc': 'Demand at the $12 price floor'},
        'QS': {'on': 'S', 'atP': 12, 'desc': 'Supply at the $12 price floor'},
    },
    'example': {
        'axes': {'x': 'Quantity', 'y': 'Price'},
        'curves': [
            {'id': 'D', 'base': 'D', 'a': 16, 'b': -0.1, 'label': 'Demand'},
            {'id': 'S', 'base': 'S', 'a': 2, 'b': 0.1, 'label': 'Supply'},
        ],
        'points': [{'q': 70, 'p': 9}, {'q': 40, 'p': 12}, {'q': 100, 'p': 12}],
        'priceLabels': {'9.00': 'P_E', '12.00': 'P_F'},
        'qtyLabels': {'70.00': 'Q_E', '40.00': 'Q_D', '100.00': 'Q_S'},
        'shades': [{'cat': 'cs', 'q': 10, 'p': 13},
                   {'cat': 'ps', 'q': 20, 'p': 10.5}, {'cat': 'ps', 'q': 20, 'p': 7},
                   {'cat': 'ps', 'q': 45, 'p': 10.5}, {'cat': 'ps', 'q': 45, 'p': 8},
                   {'cat': 'ps', 'q': 85, 'p': 11.5}],
        'nextId': 1,
    },
}

# Demand P = 30 − 0.01Q, Supply P = 6 + 0.02Q: equilibrium $22, 800. Floor $26: Q_D 400, Q_S 1,000; Demand at
# 1,000 is $20. Surplus 600, government spending $15,600, CS $800, PS 6,400 -> 10,000, DWL 14,400 (not asked).
RICE_FIGURE = {
    'type': 'graph',
    'alt': ('Market for rice. The vertical axis is the price per ton and the horizontal axis is the quantity of rice '
            'in tons. Demand starts at $30 at a quantity of 0 and slopes down. Supply starts at $6 and slopes up. '
            'Demand and Supply cross at a price of $22 and a quantity of 800 tons. A price floor at $26 is a dashed '
            'horizontal line. At $26, quantity demanded is 400 tons and quantity supplied is 1,000 tons. At 1,000 '
            'tons, Demand is at $20. Price axis labels: $30, $26, $22, $20, $6. Quantity axis labels: 400, 800, '
            '1,000.'),
    'x': {'label': 'Quantity of rice (tons)', 'max': 1200},
    'y': {'label': 'Price (per ton)', 'max': 32},
    'origin': '0',
    'curves': [
        {'label': 'Demand', 'points': [[0, 30], [1200, 18]], 'color': 'demand'},
        {'label': 'Supply', 'points': [[0, 6], [1200, 30]], 'color': 'supply'},
        {'label': 'Price floor', 'points': [[0, 26], [1200, 26]], 'dashed': True, 'labelAt': [1110, 24.6]},
    ],
    'guides': [[[0, 22], [800, 22]], [[800, 22], [800, 0]], [[400, 26], [400, 0]], [[1000, 26], [1000, 0]],
               [[0, 20], [1000, 20]]],
    'yTicks': [[30, '$30'], [26, '$26'], [22, '$22'], [20, '$20'], [6, '$6']],
    'xTicks': [[400, '400'], [800, '800'], [1000, '1,000']],
}

# Parts: (label, topic, rewatch seconds, prompt, rubric, sample that earns, sample that does not, kind, check)
FRQS = [
    {
        'title': 'Peanuts',
        'stem': 'The market for peanuts is perfectly competitive, and there are no externalities. The graph shows '
                'the market demand and supply curves for peanuts.',
        'graph': PEANUT_GRAPH,
        'parts': [
            ('a', SURP, 45,
             'Label both axes and both curves. Mark the equilibrium price, P_E, and the equilibrium quantity, Q_E.',
             'Axes labeled Price and Quantity; the downward curve labeled Demand and the upward curve labeled '
             'Supply; the equilibrium ($9, 70) marked and labeled P_E and Q_E.',
             'All labels correct, with the point marked where the curves cross.',
             'Curves labeled the wrong way round (the upward curve labeled Demand).',
             'graph', {'type': 'labels', 'axes': {'x': 'Quantity', 'y': 'Price'},
                       'curves': {'D': 'Demand', 'S': 'Supply'}, 'point': 'E0', 'price': 'P_E', 'qty': 'Q_E'}),
            ('b', SURP, 120,
             'The government sets a price floor of $12 per ton and agrees to buy any surplus. Mark the point on the '
             'demand curve at the price floor. Label the price P_F and the quantity demanded Q_D.',
             'The point on Demand at $12 is marked, with the price labeled P_F and the quantity labeled Q_D (40).',
             'Marks (40, $12) on Demand, labels $12 P_F and 40 Q_D.',
             'Marks the floor on Supply and labels 100 Q_D (mixes up demanded and supplied).',
             'graph', {'type': 'point', 'point': 'QD', 'price': 'P_F', 'qty': 'Q_D',
                       'where': 'on Demand at the $12 price floor',
                       'priceHint': 'The $12 price floor is P_F.'}),
            ('c', SURP, 120,
             'Mark the point on the supply curve at the price floor. Label the quantity supplied Q_S.',
             'The point on Supply at $12 is marked, with the quantity labeled Q_S (100).',
             'Marks (100, $12) on Supply and labels 100 Q_S.',
             'Labels 70 Q_S (the equilibrium quantity).',
             'graph', {'type': 'point', 'point': 'QS', 'qty': 'Q_S',
                       'where': 'on Supply at the $12 price floor'}),
            ('d', SURP, 149,
             'Calculate the surplus of peanuts created by the price floor. Show your work.',
             "60 tons, with Q_S − Q_D (100 − 40) shown. Consistency: use the quantities the student labeled Q_S and "
             'Q_D in the points they marked (not the computed curve values), even if a label is in the wrong place. '
             'Only the "Points the student marked" lines show the student\'s labels; the computed lines are not labels. '
             'For example, a student whose graph labels 70 as Q_D and writes 100 − 70 = 30 earns the point. When '
             'the graph labels Q_D at 40, using the equilibrium quantity (100 − 70 = 30) does not earn it.'
             + WORK_NOTE,
             'Surplus = 100 − 40 = 60 tons',
             '"100 − 70 = 30" from a student whose graph labels Q_D at 40 (used the equilibrium quantity instead of '
             'Q_D)',
             'text', None),
            ('e', SURP, 262,
             'Calculate the amount the government spends to buy the surplus. Show your work.',
             '$720, with surplus × price floor (60 × $12) shown. No consistency point: the surplus must be the '
             'correct 60, so a wrong surplus from (d) carried forward (for example 30 × $12 = $360) does not earn '
             'it. Using the price change (60 × ($12 − $9) = $180) or the quantity supplied (100 × $12) does not '
             'earn it either.' + WORK_NOTE,
             '60 × $12 = $720',
             '"60 × ($12 − $9) = $180" (used the price change instead of the price floor)',
             'text', None),
            ('f', STAKE, 286,
             'Shade the area that represents consumer surplus with the price floor.',
             'The triangle below Demand and above P_F, from 0 to Q_D, shaded as consumer surplus.',
             'Shades the small triangle above $12.',
             'Shades the original consumer surplus, above P_E out to Q_E.',
             'graph', {'type': 'shade', 'shade': 'cs',
                       'polygon': [[0, 'QD.p'], ['QD.q', 'QD.p'], [0, 16]],
                       'where': 'below Demand and above PF, from 0 out to QD'}),
            ('g', STAKE, 311,
             'Shade the area that represents producer surplus with the price floor, when the government buys the '
             'surplus.',
             'The triangle above Supply and below P_F, from 0 out to Q_S, shaded as producer surplus (every piece).',
             'Shades every piece under $12 and above Supply, out to the dashed line at 100.',
             'Stops at Q_D (forgets that the government buys the rest).',
             'graph', {'type': 'shade', 'shade': 'ps',
                       'polygon': [[0, 2], [0, 'QS.p'], ['QS.q', 'QS.p']],
                       'where': 'above Supply and below PF, from 0 out to QS (the government buys what consumers '
                                'do not, so farmers sell QS)'}),
        ],
    },
    {
        'title': 'Rice',
        'stem': 'The graph shows the market for rice, which is perfectly competitive, after the government sets a '
                'price floor of $26 per ton. The government buys any surplus at the price floor.',
        'figure': RICE_FIGURE,
        'parts': [
            ('a', SURP, 149,
             'Calculate the surplus of rice. Show your work.',
             '600 tons, with Q_S − Q_D (1,000 − 400) shown. Using the equilibrium quantity (1,000 − 800 = 200) '
             'does not earn the point.' + WORK_NOTE,
             '1,000 − 400 = 600',
             '"1,000 − 800 = 200" (used the equilibrium quantity)',
             'text', None),
            ('b', SURP, 262,
             'Calculate the amount the government spends to buy the surplus. Show your work.',
             '$15,600, with surplus × price floor (600 × $26) shown. No consistency point: the surplus must be the '
             'correct 600, so a wrong surplus from (a) carried forward (for example 200 × $26 = $5,200) does not '
             'earn it. Using the quantity supplied (1,000 × $26) or the price change (600 × $4) does not earn it '
             'either.' + WORK_NOTE,
             '600 × $26 = $15,600',
             '"1,000 × $26 = $26,000" (used the quantity supplied)',
             'text', None),
            ('c', STAKE, 286,
             'Calculate consumer surplus with the price floor. Show your work.',
             '$800, with ½ × ($30 − $26) × 400 shown. Consumer surplus before the floor (½ × 8 × 800 = $3,200) '
             'does not earn the point.' + WORK_NOTE,
             '½ × 4 × 400 = $800',
             '"½ × 8 × 800 = $3,200" (consumer surplus before the floor)',
             'text', None),
            ('d', STAKE, 311,
             'Calculate the change in producer surplus caused by the price floor. Show your work.',
             'An increase of $3,600, with both surpluses shown: ½ × ($22 − $6) × 800 = $6,400 before and '
             '½ × ($26 − $6) × 1,000 = $10,000 after (any correct way of finding $10,000 earns). The answer must '
             'say producer surplus rises (or write +$3,600); "$3,600" with no direction does not earn the point. '
             'Producer surplus only out to Q_D does not earn it.' + WORK_NOTE,
             '$10,000 − $6,400 = +$3,600, so producer surplus rises by $3,600',
             '"$3,600" (no direction)',
             'text', None),
            ('e', STAKE, 425,
             'Identify the marginal benefit and the marginal cost of the last ton of rice produced. Is the market '
             'allocatively efficient? Explain.',
             'Marginal benefit $20 and marginal cost $26, so marginal cost is greater than marginal benefit and the '
             'market is not allocatively efficient (too much is produced). Both numbers and the comparison are '
             'needed.',
             'MB = $20, MC = $26. MC is greater than MB, so too much rice is produced and it is not efficient.',
             '"MB = MC = $26, so it is efficient."',
             'text', None),
        ],
    },
    {
        'title': 'Milk',
        'stem': 'The market for milk is perfectly competitive, and there are no externalities. The government sets a '
                'price floor on milk above the equilibrium price and buys any surplus.',
        'parts': [
            ('a', SURP, 149,
             'Will there be a surplus or a shortage of milk? Explain using quantity demanded and quantity supplied.',
             'Surplus, because at the higher price quantity supplied rises and quantity demanded falls, so quantity '
             'supplied is greater than quantity demanded. "Surplus" with no comparison of quantity supplied and '
             'quantity demanded does not earn the point.',
             'Surplus. Farmers produce more at the higher price but consumers buy less, so QS > QD.',
             '"Surplus, because the price is higher." (no quantity supplied and quantity demanded)',
             'text', None),
            ('b', SURP, 193,
             'Explain why the government does not sell the milk it buys to consumers in its own country right away.',
             'Selling it at home would put the surplus back on the market (add to the quantity supplied), so the '
             'price would fall below the floor or the surplus would come back. Naming what the government does '
             'instead (store, export, destroy) without the reason does not earn the point.',
             'Selling it here would add the surplus back to the market and push the price below the floor.',
             '"Because the government stores it for later." (what it does, not why)',
             'text', None),
            ('c', STAKE, 220,
             'Are milk consumers made better off or worse off by the price floor? Explain.',
             'Worse off, because they pay a higher price, buy less, or consumer surplus decreases (any of these '
             'reasons earns). "Worse off" with no reason does not earn the point.',
             'Worse off. They pay more for milk and buy less of it.',
             '"Better off, because there is more milk."',
             'text', None),
            ('d', STAKE, 232,
             'Are dairy farmers made better off or worse off by the price floor? Explain.',
             'Better off, because they get a higher price, sell more (the government buys what consumers do not), '
             'or producer surplus increases. Any of these reasons earns. "Better off" with no reason does not earn '
             'the point.',
             'Better off. They get a higher price and the government buys the extra milk, so they sell more.',
             '"Worse off, because they cannot sell all their milk." (ignores the government purchase)',
             'text', None),
            ('e', STAKE, 340,
             'Consumer surplus plus producer surplus is larger with the price floor than without it. Explain why the '
             'price floor still causes deadweight loss.',
             "The government's spending to buy the surplus must be subtracted, and it is larger than the gain in "
             'consumer plus producer surplus. Naming government spending (buying the surplus) as a cost that must '
             'be subtracted earns the point, even without comparing its size to the gain. "Because consumers are '
             'worse off" or a wasted surplus with no government spending does not earn it.',
             'The government pays for the surplus milk, and that cost is bigger than what producers gain, so society '
             'loses overall.',
             '"Because consumers are worse off." (no government spending)',
             'text', None),
            ('f', STAKE, 425,
             'At the quantity of milk produced with the price floor, compare marginal benefit and marginal cost. Is '
             'too much or too little milk produced?',
             'Marginal cost is greater than marginal benefit, so too much milk is produced (overallocation of '
             'resources). "Too much" with no marginal benefit and marginal cost comparison does not earn the point.',
             'MC > MB at the quantity produced, so too much milk is produced.',
             '"Too little, because consumers buy less."',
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
