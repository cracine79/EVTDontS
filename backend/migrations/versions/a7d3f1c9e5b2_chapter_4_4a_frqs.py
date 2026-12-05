"""Chapter 4.4a FRQs: three FRQs, nineteen points

Approved in the "4.4a Price Floors and Minimum Wage FRQ Review" doc (2026-12-04), with FRQ 2's numbers changed so
producer surplus falls (FRQ 1's rises). FRQ 1 (lifeguards) is answered on the graph builder with no curve shift:
students mark where the $18 minimum wage meets Demand and Supply, the point on Supply below Q_D, and shade consumer
surplus (firms), producer surplus (workers) and deadweight loss; (d) is typed. FRQ 2 (warehouse workers) is typed
calculations from a given graph. FRQ 3 (grocery cashiers) is typed concepts. Parts are tagged with the 4.4a topics
so scores count toward topic mastery.

Matched by chapter and topic name (ids differ between local and live databases); every step is a
no-op once applied.

Revision ID: a7d3f1c9e5b2
Revises: e6c2a8f4d1b9
Create Date: 2026-12-04
"""
from alembic import op
import sqlalchemy as sa

revision = 'a7d3f1c9e5b2'
down_revision = 'e6c2a8f4d1b9'
branch_labels = None
depends_on = None

CHAPTER = '4.4a Price Floors - Minimum Wage'
LABOR = 'Labor Markets and Binding Minimum Wages'
WINNERS = 'Winners, Losers and Deadweight Loss'

WORK_NOTE = (' Writing the calculation with the numbers (for example 60 − 20 = 40) counts as work shown; '
             'dollar signs and labels are not required. A correct number with no work does not earn the point.')

LABELS = {
    'axisY': ['Wage', 'Quantity of labor', 'Price', 'Quantity'],
    'axisX': ['Quantity of labor', 'Wage', 'Quantity', 'Price'],
    'curve': ['Demand', 'Supply', 'Supply + Tax', 'Supply − Subsidy'],
    'price': ['W_E', 'W_min', 'P_E', 'P_C', 'P_F'],
    'qty': ['Q_E', 'Q_T', 'Q_D', 'Q_S'],
}
LABEL_HELP = {
    'W_E': 'equilibrium wage', 'W_min': 'minimum wage', 'P_E': 'equilibrium price',
    'P_C': 'price ceiling', 'P_F': 'price floor', 'Q_E': 'equilibrium quantity',
    'Q_T': 'quantity after tax', 'Q_D': 'quantity demanded', 'Q_S': 'quantity supplied',
}

# Demand W = 22 − 0.2Q, Supply W = 6 + 0.2Q: equilibrium $14, 40. Minimum wage $18: Q_D 20, Q_S 60;
# Supply at 20 is $10. CS 160 -> 40, PS 160 -> 200, DWL 80.
LIFEGUARD_GRAPH = {
    'x': {'max': 100, 'step': 10},
    'y': {'max': 24, 'step': 2, 'prefix': '$'},
    'curves': [{'id': 'D', 'a': 22, 'b': -0.2}, {'id': 'S', 'a': 6, 'b': 0.2}],
    'labels': LABELS,
    'labelHelp': LABEL_HELP,
    'noShift': True,
    'shades': [
        {'id': 'cs', 'name': 'Consumer surplus (firms)', 'short': 'consumer surplus', 'color': '--u2'},
        {'id': 'ps', 'name': 'Producer surplus (workers)', 'short': 'producer surplus', 'color': '--u4'},
        {'id': 'dwl', 'name': 'Deadweight loss', 'short': 'DWL', 'color': '--u3'},
    ],
    'derived': {
        'E0': {'cross': ['D', 'S'], 'desc': 'Equilibrium, where Demand crosses Supply'},
        'QD': {'on': 'D', 'atP': 18, 'desc': 'Demand at the $18 minimum wage (quantity of labor demanded)'},
        'QS': {'on': 'S', 'atP': 18, 'desc': 'Supply at the $18 minimum wage (quantity of labor supplied)'},
        'SQ': {'on': 'S', 'atQ': 'QD', 'desc': 'Supply at the quantity demanded (lowest wage the last worker hired would accept)'},
    },
    'example': {
        'axes': {'x': 'Quantity of labor', 'y': 'Wage'},
        'curves': [
            {'id': 'D', 'base': 'D', 'a': 22, 'b': -0.2, 'label': 'Demand'},
            {'id': 'S', 'base': 'S', 'a': 6, 'b': 0.2, 'label': 'Supply'},
        ],
        'points': [{'q': 40, 'p': 14}, {'q': 20, 'p': 18}, {'q': 60, 'p': 18}, {'q': 20, 'p': 10}],
        'priceLabels': {'14.00': 'W_E', '18.00': 'W_min'},
        'qtyLabels': {'40.00': 'Q_E', '20.00': 'Q_D', '60.00': 'Q_S'},
        'shades': [{'cat': 'cs', 'q': 5, 'p': 19.5},
                   {'cat': 'ps', 'q': 10, 'p': 16}, {'cat': 'ps', 'q': 10, 'p': 12}, {'cat': 'ps', 'q': 5, 'p': 9},
                   {'cat': 'dwl', 'q': 25, 'p': 16}, {'cat': 'dwl', 'q': 25, 'p': 12}],
        'nextId': 1,
    },
}

# Demand W = 16 − 0.005L, Supply W = 1 + 0.01L: equilibrium $11, 1,000. Minimum wage $14: Q_D 400, Q_S 1,300;
# Supply at 400 is $5. CS 2,500 -> 400, PS 5,000 -> 4,400, DWL 2,700.
WAREHOUSE_FIGURE = {
    'type': 'graph',
    'alt': ('Labor market for warehouse workers. The vertical axis is the wage per hour and the horizontal axis is the '
            'quantity of labor (workers). Demand starts at $16 at a quantity of 0 and slopes down. Supply starts at $1 '
            'and slopes up. Demand and Supply cross at a wage of $11 and a quantity of 1,000 workers. A minimum wage '
            'at $14 is a dashed horizontal line. At $14, quantity of labor demanded is 400 workers and quantity of '
            'labor supplied is 1,300 workers. At 400 workers, Supply is at $5. Wage axis labels: $16, $14, $11, $5, '
            '$1. Quantity axis labels: 400, 1,000, 1,300.'),
    'x': {'label': 'Quantity of labor (workers)', 'max': 1600},
    'y': {'label': 'Wage (per hour)', 'max': 18},
    'origin': '0',
    'curves': [
        {'label': 'Demand', 'points': [[0, 16], [1600, 8]], 'color': 'demand'},
        {'label': 'Supply', 'points': [[0, 1], [1600, 17]], 'color': 'supply'},
        {'label': 'Minimum wage', 'points': [[0, 14], [1600, 14]], 'dashed': True, 'labelAt': [1440, 13.1]},
    ],
    'guides': [[[0, 11], [1000, 11]], [[1000, 11], [1000, 0]], [[0, 5], [400, 5]], [[400, 14], [400, 0]],
               [[1300, 14], [1300, 0]]],
    'yTicks': [[16, '$16'], [14, '$14'], [11, '$11'], [5, '$5'], [1, '$1']],
    'xTicks': [[400, '400'], [1000, '1,000'], [1300, '1,300']],
}

# Parts: (label, topic, rewatch seconds, prompt, rubric, sample that earns, sample that does not, kind, check)
FRQS = [
    {
        'title': 'Lifeguards',
        'stem': 'The labor market for lifeguards at swimming pools in a town is perfectly competitive. The graph shows '
                'the demand for and supply of lifeguards.',
        'graph': LIFEGUARD_GRAPH,
        'parts': [
            ('a', LABOR, 300,
             'Label both axes and both curves. Mark the equilibrium wage, W_E, and the equilibrium quantity of labor, '
             'Q_E.',
             'Axes labeled Wage and Quantity of labor; the downward curve labeled Demand and the upward curve labeled '
             'Supply; the equilibrium ($14, 40) marked and labeled W_E and Q_E.',
             'All labels correct, with the point marked where the curves cross.',
             'Axes labeled Price and Quantity, or curves labeled the wrong way round.',
             'graph', {'type': 'labels', 'axes': {'x': 'Quantity of labor', 'y': 'Wage'},
                       'curves': {'D': 'Demand', 'S': 'Supply'}, 'point': 'E0', 'price': 'W_E', 'qty': 'Q_E'}),
            ('b', LABOR, 433,
             'The government sets a minimum wage of $18 per hour. Mark the point on the demand curve at the minimum '
             'wage. Label the wage W_min and the quantity of labor demanded Q_D.',
             'The point on Demand at $18 is marked, with the wage labeled W_min and the quantity labeled Q_D (20).',
             'Marks (20, $18) on Demand, labels $18 W_min and 20 Q_D.',
             'Marks the minimum wage on Supply and labels 60 Q_D (mixes up demanded and supplied).',
             'graph', {'type': 'point', 'point': 'QD', 'price': 'W_min', 'qty': 'Q_D',
                       'where': 'on Demand at the $18 minimum wage',
                       'priceHint': 'The $18 minimum wage is W_min.'}),
            ('c', LABOR, 433,
             'Mark the point on the supply curve at the minimum wage. Label the quantity of labor supplied Q_S.',
             'The point on Supply at $18 is marked, with the quantity labeled Q_S (60).',
             'Marks (60, $18) on Supply and labels 60 Q_S.',
             'Labels 40 Q_S (the equilibrium quantity).',
             'graph', {'type': 'point', 'point': 'QS', 'qty': 'Q_S',
                       'where': 'on Supply at the $18 minimum wage'}),
            ('d', LABOR, 444,
             'Calculate the number of lifeguards who are unemployed because of the minimum wage. Show your work.',
             "40 lifeguards, with Q_S − Q_D (60 − 20) shown. Consistency: the student's own Q_S minus Q_D from their "
             'graph earns the point. Using the equilibrium quantity (60 − 40 = 20) does not earn it.' + WORK_NOTE,
             'Unemployment = 60 − 20 = 40 lifeguards',
             '"60 − 40 = 20" (used the equilibrium quantity)',
             'text', None),
            ('e', WINNERS, 687,
             'A pool owner secretly pays a lifeguard in cash, below the minimum wage. Mark the point on the supply '
             'curve that shows the lowest wage the last lifeguard hired at Q_D would accept.',
             'The point on Supply at Q_D (20, $10) is marked.',
             'Goes straight down from Q_D to Supply and marks $10.',
             'Marks the equilibrium point ($14).',
             'graph', {'type': 'point', 'point': 'SQ',
                       'where': 'on Supply, straight below Q_D',
                       'ok': 'Marked on Supply straight below Q_D: $10 is the lowest wage that lifeguard would accept.'}),
            ('f', WINNERS, 620,
             'Shade the area that represents consumer surplus (the surplus pool owners receive) with the minimum wage.',
             'The triangle below Demand and above W_min, from 0 to Q_D, shaded as consumer surplus.',
             'Shades the small triangle above $18.',
             'Shades the original consumer surplus, above W_E out to Q_E.',
             'graph', {'type': 'shade', 'shade': 'cs',
                       'polygon': [[0, 'QD.p'], ['QD.q', 'QD.p'], [0, 22]],
                       'where': 'below Demand and above Wmin, from 0 out to QD'}),
            ('g', WINNERS, 586,
             'Shade the area that represents producer surplus (the surplus lifeguards receive) with the minimum wage.',
             'The area above Supply and below W_min, from 0 to Q_D, shaded as producer surplus (every piece).',
             'Shades every piece under $18, left of the dashed line at Q_D.',
             'Shades below W_min all the way out to Q_S.',
             'graph', {'type': 'shade', 'shade': 'ps',
                       'polygon': [[0, 6], [0, 'QD.p'], ['QD.q', 'QD.p'], ['SQ.q', 'SQ.p']],
                       'where': 'above Supply and below Wmin, from 0 out to QD (only workers who are hired gain)'}),
            ('h', WINNERS, 650,
             'Shade the area that represents deadweight loss.',
             'The triangle between Demand and Supply, from Q_D to Q_E, shaded as deadweight loss (both pieces).',
             'Shades the triangle pointing to the original equilibrium.',
             'Shades the unemployment area between Q_D and Q_S.',
             'graph', {'type': 'shade', 'shade': 'dwl',
                       'polygon': [['QD.q', 'QD.p'], ['SQ.q', 'SQ.p'], ['E0.q', 'E0.p']],
                       'where': 'the triangle between Demand and Supply, from QD out to QE'}),
        ],
    },
    {
        'title': 'Warehouse workers',
        'stem': 'The graph shows the labor market for warehouse workers in a city, which is perfectly competitive, '
                'after the government sets a minimum wage of $14 per hour.',
        'figure': WAREHOUSE_FIGURE,
        'parts': [
            ('a', LABOR, 444,
             'Calculate the number of workers who are unemployed because of the minimum wage. Show your work.',
             '900 workers, with Q_S − Q_D (1,300 − 400) shown. Using the equilibrium quantity (1,300 − 1,000 = 300) '
             'does not earn the point.' + WORK_NOTE,
             '1,300 − 400 = 900',
             '"1,300 − 1,000 = 300" (used the equilibrium quantity)',
             'text', None),
            ('b', WINNERS, 620,
             'Calculate consumer surplus (the surplus firms receive) with the minimum wage. Show your work.',
             '$400, with ½ × ($16 − $14) × 400 shown. Using the quantity supplied (½ × 2 × 1,300) does not earn the '
             'point.' + WORK_NOTE,
             '½ × 2 × 400 = $400',
             '"½ × 2 × 1,300 = $1,300" (used the quantity supplied)',
             'text', None),
            ('c', WINNERS, 586,
             'Calculate the change in producer surplus (the surplus workers receive) caused by the minimum wage. Show '
             'your work.',
             'A decrease of $600, with both surpluses shown: ½ × ($11 − $1) × 1,000 = $5,000 before and '
             '($14 − $5) × 400 + ½ × ($5 − $1) × 400 = $4,400 after (any correct way of finding $4,400 earns). '
             'The answer must say producer surplus falls (or write −$600); "$600" with no direction does not earn '
             'the point. Producer surplus out to Q_S (½ × 13 × 1,300) does not earn it.' + WORK_NOTE,
             '$4,400 − $5,000 = −$600, so producer surplus falls by $600',
             '"½ × 13 × 1,300 = $8,450" (producer surplus out to Q_S, which workers without jobs never get)',
             'text', None),
            ('d', WINNERS, 650,
             'Calculate the deadweight loss caused by the minimum wage. Show your work.',
             '$2,700, with ½ × ($14 − $5) × (1,000 − 400) shown. Social surplus before minus after '
             '($7,500 − $4,800) also earns the point. Using $14 − $11 as the height (½ × 3 × 600 = $900) or '
             'leaving out the ½ ($5,400) does not earn it.' + WORK_NOTE,
             '½ × 9 × 600 = $2,700',
             '"½ × 3 × 600 = $900" (used $14 − $11 instead of $14 − $5)',
             'text', None),
            ('e', LABOR, 391,
             'Suppose instead that the government had set the minimum wage at $10 per hour. What would the wage and '
             'the number of workers hired be? Explain.',
             '$11 and 1,000 workers, because $10 is below the equilibrium wage, so the minimum wage is not binding '
             '(has no effect). Both numbers and the reason are needed.',
             '$11 and 1,000 workers. A $10 minimum is below the $11 equilibrium wage, so it has no effect.',
             '"$10 per hour, and firms hire more workers."',
             'text', None),
        ],
    },
    {
        'title': 'Grocery cashiers',
        'stem': 'The labor market for grocery store cashiers in a town is perfectly competitive, and there are no '
                'externalities. The government sets a minimum wage above the equilibrium wage.',
        'parts': [
            ('a', LABOR, 444,
             'Will there be a surplus or a shortage of labor? Explain using the quantity of labor demanded and the '
             'quantity of labor supplied.',
             'Surplus of labor (unemployment), because at the higher wage quantity of labor supplied rises and '
             'quantity of labor demanded falls, so quantity supplied is greater than quantity demanded. "Surplus" '
             'with no comparison of quantity supplied and quantity demanded does not earn the point.',
             'Surplus. At the higher wage more people want to work but stores hire fewer, so QS > QD. That is '
             'unemployment.',
             '"Surplus, because the wage is higher." (no quantity supplied and quantity demanded)',
             'text', None),
            ('b', WINNERS, 495,
             'Identify one group of cashiers that is made better off by the minimum wage and one group that is made '
             'worse off.',
             'Both groups. Better off: cashiers who keep or find jobs, because they earn a higher wage. Worse off: '
             'cashiers who want to work but cannot find a job (the unemployed). One group alone does not earn the '
             'point.',
             "Cashiers who still have jobs get paid more. Cashiers who lose their jobs or can't get hired are worse "
             'off.',
             '"Cashiers are better off because they earn more." (only one group)',
             'text', None),
            ('c', WINNERS, 486,
             'Are grocery stores made better off or worse off by the minimum wage? Explain.',
             'Worse off, because they pay a higher wage or hire fewer workers (either reason earns). "Worse off" with '
             'no reason does not earn the point.',
             'Worse off. They have to pay more per hour, so they hire fewer cashiers.',
             '"Better off, because more people want to work for them."',
             'text', None),
            ('d', WINNERS, 609,
             'Will producer surplus (the surplus cashiers receive) definitely increase? Explain.',
             'No. Cashiers who are employed gain from the higher wage, but cashiers who lose jobs (fewer are hired) '
             'lose surplus, so producer surplus rises or falls depending on which is larger. Both sides are needed: '
             'the gain from the higher wage and the loss from fewer jobs.',
             'No. Workers with jobs gain from the higher wage, but fewer are hired, so it depends on which effect is '
             'bigger.',
             '"Yes, because cashiers are paid a higher wage."',
             'text', None),
            ('e', WINNERS, 665,
             'At the quantity of labor hired with the minimum wage, compare marginal benefit and marginal cost. Is the '
             'market allocatively efficient?',
             'Marginal benefit is greater than marginal cost, so the market is not allocatively efficient (too few '
             'workers are hired). "Not efficient because there is an underallocation of resources" also earns the '
             'point. "Not efficient" with no MB and MC comparison and no underallocation does not earn it.',
             'MB > MC at the quantity hired, so it is not allocatively efficient.',
             '"It is not efficient because there is unemployment." (no MB and MC, no underallocation)',
             'text', None),
            ('f', WINNERS, 687,
             'Explain why a black market for cashiers might develop.',
             'Some stores want to hire below the minimum wage and unemployed cashiers would work for less, so they '
             'make illegal deals below the legal wage (for example, paying cash under the table). The reason must '
             'mention unemployed workers willing to work for less or employers wanting to pay less than the minimum '
             'wage. "Because the minimum wage is a law" does not earn the point.',
             'Unemployed cashiers would take less than the minimum wage, so a store pays them in cash under the '
             'table.',
             '"Because the minimum wage is a law."',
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
