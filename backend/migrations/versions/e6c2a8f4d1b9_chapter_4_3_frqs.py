"""Chapter 4.3 FRQs: three FRQs, nineteen points

Approved as drafted in the "4.3 Price Ceilings FRQ Review" doc (2026-12-04). FRQ 1 (bread) is answered on the
graph builder with no curve shift: students mark where the $5 ceiling meets Supply and Demand, the point on
Demand above Q_S, and shade consumer surplus, producer surplus and deadweight loss; (d) is typed. FRQ 2
(infant formula) is typed calculations from a given graph. FRQ 3 (plywood) is typed concepts. Parts are tagged
with the 4.3 topics so scores count toward topic mastery.

Matched by chapter and topic name (ids differ between local and live databases); every step is a
no-op once applied.

Revision ID: e6c2a8f4d1b9
Revises: d1e5a8c2f7b4
Create Date: 2026-12-04
"""
from alembic import op
import sqlalchemy as sa

revision = 'e6c2a8f4d1b9'
down_revision = 'd1e5a8c2f7b4'
branch_labels = None
depends_on = None

CHAPTER = '4.3 Price Ceilings'
SHORT = 'Price Ceilings and Shortages'
SURPLUS = 'Surplus, Deadweight Loss and Efficiency'
BLACK = 'Black Markets and Non-Price Allocation'

WORK_NOTE = (' Writing the calculation with the numbers (for example 70 − 30 = 40) counts as work shown; '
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

# Demand P = 12 − 0.1Q, Supply P = 2 + 0.1Q: equilibrium $7, 50. Ceiling $5: Q_S 30, Q_D 70; Demand at 30 is $9.
# CS 125 -> 165, PS 125 -> 45, DWL 40.
BREAD_GRAPH = {
    'x': {'max': 100, 'step': 10},
    'y': {'max': 12, 'step': 1, 'prefix': '$'},
    'curves': [{'id': 'D', 'a': 12, 'b': -0.1}, {'id': 'S', 'a': 2, 'b': 0.1}],
    'labels': LABELS,
    'labelHelp': LABEL_HELP,
    'noShift': True,
    'shades': [
        {'id': 'cs', 'name': 'Consumer surplus', 'short': 'consumer surplus', 'color': '--u2'},
        {'id': 'ps', 'name': 'Producer surplus', 'short': 'producer surplus', 'color': '--u4'},
        {'id': 'dwl', 'name': 'Deadweight loss', 'short': 'DWL', 'color': '--u3'},
    ],
    'derived': {
        'E0': {'cross': ['D', 'S'], 'desc': 'Equilibrium, where Demand crosses Supply'},
        'QS': {'on': 'S', 'atP': 5, 'desc': 'Supply at the $5 price ceiling (quantity supplied)'},
        'QD': {'on': 'D', 'atP': 5, 'desc': 'Demand at the $5 price ceiling (quantity demanded)'},
        'PD': {'on': 'D', 'atQ': 'QS', 'desc': 'Demand at the quantity supplied (highest price a buyer would pay)'},
    },
    'example': {
        'axes': {'x': 'Quantity', 'y': 'Price'},
        'curves': [
            {'id': 'D', 'base': 'D', 'a': 12, 'b': -0.1, 'label': 'Demand'},
            {'id': 'S', 'base': 'S', 'a': 2, 'b': 0.1, 'label': 'Supply'},
        ],
        'points': [{'q': 50, 'p': 7}, {'q': 30, 'p': 5}, {'q': 70, 'p': 5}, {'q': 30, 'p': 9}],
        'priceLabels': {'7.00': 'P_E', '5.00': 'P_C'},
        'qtyLabels': {'50.00': 'Q_E', '30.00': 'Q_S', '70.00': 'Q_D'},
        'shades': [{'cat': 'cs', 'q': 10, 'p': 10}, {'cat': 'cs', 'q': 10, 'p': 8}, {'cat': 'cs', 'q': 10, 'p': 6},
                   {'cat': 'ps', 'q': 5, 'p': 4}, {'cat': 'dwl', 'q': 40, 'p': 7.5}, {'cat': 'dwl', 'q': 40, 'p': 6.5}],
        'nextId': 1,
    },
}

# Demand P = 36 − 0.02Q, Supply P = 6 + 0.01Q: equilibrium $16, 1,000. Ceiling $10: Q_S 400, Q_D 1,300;
# Demand at 400 is $28. CS 10,000 -> 8,800, PS 5,000 -> 800, DWL 5,400.
FORMULA_FIGURE = {
    'type': 'graph',
    'alt': ('Market for infant formula. Demand starts at $36 at a quantity of 0 and slopes down. Supply starts at $6 '
            'and slopes up. Demand and Supply cross at a price of $16 and a quantity of 1,000 cans. A price ceiling '
            'at $10 is a dashed horizontal line. At $10, quantity supplied is 400 cans and quantity demanded is '
            '1,300 cans. At 400 cans, Demand is at $28. Price axis labels: $36, $28, $16, $10, $6. Quantity axis '
            'labels: 400, 1,000, 1,300.'),
    'x': {'label': 'Quantity of infant formula (cans)', 'max': 1600},
    'y': {'label': 'Price', 'max': 40},
    'origin': '0',
    'curves': [
        {'label': 'Demand', 'points': [[0, 36], [1600, 4]], 'color': 'demand'},
        {'label': 'Supply', 'points': [[0, 6], [1600, 22]], 'color': 'supply'},
        {'label': 'Price ceiling', 'points': [[0, 10], [1600, 10]], 'dashed': True, 'labelAt': [1420, 11.6]},
    ],
    'guides': [[[0, 28], [400, 28]], [[0, 16], [1000, 16]], [[400, 28], [400, 0]], [[1000, 16], [1000, 0]],
               [[1300, 10], [1300, 0]]],
    'yTicks': [[36, '$36'], [28, '$28'], [16, '$16'], [10, '$10'], [6, '$6']],
    'xTicks': [[400, '400'], [1000, '1,000'], [1300, '1,300']],
}

# Parts: (label, topic, rewatch seconds, prompt, rubric, sample that earns, sample that does not, kind, check)
FRQS = [
    {
        'title': 'Bread',
        'stem': 'The market for bread is perfectly competitive, and there are no externalities. The graph shows the '
                'market demand and supply curves for bread.',
        'graph': BREAD_GRAPH,
        'parts': [
            ('a', SHORT, 135,
             'Label both axes and both curves. Mark the equilibrium price, P_E, and the equilibrium quantity, Q_E.',
             'Axes labeled Price and Quantity; the downward curve labeled Demand and the upward curve labeled '
             'Supply; the equilibrium ($7, 50) marked and labeled P_E and Q_E.',
             'All labels correct, with the point marked where the curves cross.',
             'Curves labeled the wrong way round (the upward curve labeled Demand).',
             'graph', {'type': 'labels', 'axes': {'x': 'Quantity', 'y': 'Price'},
                       'curves': {'D': 'Demand', 'S': 'Supply'}, 'point': 'E0', 'price': 'P_E', 'qty': 'Q_E'}),
            ('b', SHORT, 260,
             'The government sets a price ceiling of $5 per loaf. Mark the point on the supply curve at the price '
             'ceiling. Label the price P_C and the quantity supplied Q_S.',
             'The point on Supply at $5 is marked, with the price labeled P_C and the quantity labeled Q_S (30).',
             'Marks (30, $5) on Supply, labels $5 P_C and 30 Q_S.',
             'Marks the ceiling on Demand and labels 70 Q_S (mixes up supplied and demanded).',
             'graph', {'type': 'point', 'point': 'QS', 'price': 'P_C', 'qty': 'Q_S',
                       'where': 'on Supply at the $5 price ceiling',
                       'priceHint': 'The $5 price ceiling is P_C.'}),
            ('c', SHORT, 260,
             'Mark the point on the demand curve at the price ceiling. Label the quantity demanded Q_D.',
             'The point on Demand at $5 is marked, with the quantity labeled Q_D (70).',
             'Marks (70, $5) on Demand and labels 70 Q_D.',
             'Labels 50 Q_D (the equilibrium quantity).',
             'graph', {'type': 'point', 'point': 'QD', 'qty': 'Q_D',
                       'where': 'on Demand at the $5 price ceiling'}),
            ('d', SHORT, 268,
             'Calculate the size of the shortage. Show your work.',
             "40 loaves, with Q_D − Q_S (70 − 30) shown. Consistency: the student's own Q_D minus Q_S from their "
             'graph earns the point. Using the equilibrium quantity (50 − 30 = 20) does not earn it.' + WORK_NOTE,
             'Shortage = 70 − 30 = 40 loaves',
             '"50 − 30 = 20" (used the equilibrium quantity)',
             'text', None),
            ('e', BLACK, 683,
             'Some buyers would pay more than the price ceiling. Mark the point on the demand curve that shows the '
             'highest price a buyer would pay for the last loaf sold at Q_S.',
             'The point on Demand at Q_S (30, $9) is marked.',
             'Goes straight up from Q_S to Demand and marks $9.',
             'Marks the equilibrium point ($7).',
             'graph', {'type': 'point', 'point': 'PD',
                       'where': 'on Demand, straight above Q_S',
                       'ok': 'Marked on Demand straight above Q_S: $9 is the most a buyer would pay for that loaf.'}),
            ('f', SURPLUS, 466,
             'Shade the area that represents consumer surplus with the price ceiling.',
             'The area below Demand and above P_C, from 0 to Q_S, shaded as consumer surplus (every piece).',
             'Shades the triangle and both bands up to the dashed line at Q_S.',
             'Shades above P_C all the way out to Q_D.',
             'graph', {'type': 'shade', 'shade': 'cs',
                       'polygon': [[0, 'QS.p'], ['QS.q', 'QS.p'], ['PD.q', 'PD.p'], [0, 12]],
                       'where': 'below Demand and above PC, from 0 out to QS (buyers only gain on what is sold)'}),
            ('g', SURPLUS, 509,
             'Shade the area that represents producer surplus with the price ceiling.',
             'The triangle below P_C and above Supply, from 0 to Q_S, shaded as producer surplus.',
             'Shades the small triangle under $5.',
             'Shades the original producer surplus, under P_E out to Q_E.',
             'graph', {'type': 'shade', 'shade': 'ps',
                       'polygon': [[0, 'QS.p'], ['QS.q', 'QS.p'], [0, 2]],
                       'where': 'below PC and above Supply, from 0 out to QS'}),
            ('h', SURPLUS, 548,
             'Shade the area that represents deadweight loss.',
             'The triangle between Demand and Supply, from Q_S to Q_E, shaded as deadweight loss (both pieces).',
             'Shades the triangle pointing to the original equilibrium.',
             'Shades the shortage area between Q_S and Q_D.',
             'graph', {'type': 'shade', 'shade': 'dwl',
                       'polygon': [['QS.q', 'QS.p'], ['PD.q', 'PD.p'], ['E0.q', 'E0.p']],
                       'where': 'the triangle between Demand and Supply, from QS out to QE'}),
        ],
    },
    {
        'title': 'Infant formula',
        'stem': 'The graph shows the market for infant formula, which is perfectly competitive, after the government '
                'sets a price ceiling of $10 per can.',
        'figure': FORMULA_FIGURE,
        'parts': [
            ('a', SHORT, 268,
             'Calculate the size of the shortage. Show your work.',
             '900 cans, with Q_D − Q_S (1,300 − 400) shown. Using the equilibrium quantity (1,300 − 1,000 = 300) '
             'does not earn the point.' + WORK_NOTE,
             '1,300 − 400 = 900',
             '"1,300 − 1,000 = 300" (used the equilibrium quantity)',
             'text', None),
            ('b', SURPLUS, 509,
             'Calculate producer surplus with the price ceiling. Show your work.',
             '$800, with ½ × ($10 − $6) × 400 shown. Using quantity demanded (½ × 4 × 1,300) does not earn the '
             'point.' + WORK_NOTE,
             '½ × 4 × 400 = $800',
             '"½ × 4 × 1,300 = $2,600" (used quantity demanded)',
             'text', None),
            ('c', SURPLUS, 466,
             'Calculate the change in consumer surplus caused by the price ceiling. Show your work.',
             'A decrease of $1,200, with both surpluses shown: ½ × ($36 − $16) × 1,000 = $10,000 before and '
             '($28 − $10) × 400 + ½ × ($36 − $28) × 400 = $8,800 after (any correct way of finding $8,800 earns). '
             'The answer must say consumer surplus falls (or write −$1,200); "$1,200" with no direction does not '
             'earn the point. Consumer surplus out to Q_D (½ × 26 × 1,300) does not earn it.' + WORK_NOTE,
             '$8,800 − $10,000 = −$1,200, so consumer surplus falls by $1,200',
             '"½ × 26 × 1,300 = $16,900" (consumer surplus out to Q_D, which buyers never get)',
             'text', None),
            ('d', SURPLUS, 548,
             'Calculate the deadweight loss caused by the price ceiling. Show your work.',
             '$5,400, with ½ × ($28 − $10) × (1,000 − 400) shown. Social surplus before minus after '
             '($15,000 − $9,600) also earns the point. Using $16 − $10 as the height (½ × 6 × 600 = $1,800) or '
             'leaving out the ½ ($10,800) does not earn it.' + WORK_NOTE,
             '½ × 18 × 600 = $5,400',
             '"½ × 6 × 600 = $1,800" (used $16 − $10 instead of $28 − $10)',
             'text', None),
            ('e', BLACK, 683,
             'A parent offers to pay a seller more than $10 per can, which is illegal under the price ceiling. What '
             'is the highest price a buyer would be willing to pay for the 400th can? Explain using the graph.',
             '$28, because the demand curve at 400 cans shows that buyer\'s willingness to pay (marginal benefit). '
             '"$28" with no reason does not earn the point.',
             '$28. Demand is at $28 at a quantity of 400, so that buyer values the can at $28.',
             '"$16, the equilibrium price"',
             'text', None),
        ],
    },
    {
        'title': 'Plywood',
        'stem': 'After a hurricane, the market for plywood is perfectly competitive, and there are no externalities. '
                'The government sets a price ceiling on plywood below the equilibrium price.',
        'parts': [
            ('a', SHORT, 268,
             'Will there be a shortage or a surplus of plywood? Explain using quantity demanded and quantity '
             'supplied.',
             'Shortage, because at the lower price quantity demanded rises and quantity supplied falls, so quantity '
             'demanded is greater than quantity supplied. "Shortage" with no comparison of quantity demanded and '
             'quantity supplied does not earn the point.',
             'Shortage. At the lower price, buyers want more plywood and sellers offer less, so QD > QS.',
             '"Shortage, because the price is lower." (no quantity demanded and quantity supplied)',
             'text', None),
            ('b', SURPLUS, 351,
             'Identify one group of plywood buyers that is made better off by the price ceiling and one group that '
             'is made worse off.',
             'Both groups. Better off: buyers who still get plywood, because they pay a lower price. Worse off: '
             'buyers who want plywood but cannot get it because of the shortage (including buyers willing to pay '
             'more than the ceiling). One group alone does not earn the point.',
             "Buyers who get plywood pay less. Buyers who can't find any, even though they'd pay more, are worse off.",
             '"Buyers are better off because the price is lower." (only one group)',
             'text', None),
            ('c', SURPLUS, 412,
             'Are plywood sellers made better off or worse off by the price ceiling? Explain.',
             'Worse off, because they sell at a lower price or sell a smaller quantity (either reason earns). '
             '"Worse off" with no reason does not earn the point.',
             'Worse off. They get a lower price and sell less plywood.',
             '"Better off, because more people want to buy."',
             'text', None),
            ('d', SURPLUS, 613,
             'At the quantity of plywood sold with the price ceiling, compare marginal benefit and marginal cost. Is '
             'the market allocatively efficient?',
             'Marginal benefit is greater than marginal cost, so the market is not allocatively efficient (too little '
             'is produced). "Not efficient because there is an underallocation of resources" also earns the point. '
             '"Not efficient" with no MB and MC comparison and no underallocation does not earn it.',
             'MB > MC at the quantity sold, so it is not allocatively efficient. Too little plywood is produced.',
             '"It is not efficient because there is a shortage." (no MB and MC, no underallocation)',
             'text', None),
            ('e', BLACK, 663,
             'Explain why a black market for plywood might develop.',
             'Because of the shortage, some buyers who cannot get plywood are willing to pay more than the ceiling, '
             'so sellers sell to them illegally above the legal price. The reason must mention the shortage or '
             'buyers willing to pay more than the ceiling. "Because the price ceiling is illegal" does not earn the '
             'point.',
             'Some buyers would pay more than the ceiling to get plywood, so sellers sell it illegally at a higher '
             'price.',
             '"Because the price ceiling is illegal."',
             'text', None),
            ('f', BLACK, 745,
             'Because price can no longer decide who gets the plywood, sellers must use another method. Identify one '
             'method of allocation other than price.',
             'Any non-price method: a lottery, first come first served, or favoritism (sellers choose who they '
             'like). "Whoever pays the most" is the price mechanism and does not earn the point.',
             'First come, first served.',
             '"Whoever pays the most." (that is the price mechanism)',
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
