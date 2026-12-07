"""Chapter 2.8 FRQs: two FRQs, eleven points

Approved in the "Chapter 2.8 FRQ Review" doc (2026-12-07): kept 11 points; MB and MC as price labels on the graph;
1(d) does not need the dollar amounts; 1(g) "60, because that's the equilibrium" earns. After the grading test
(2026-12-07): 1(d) "MB and MC aren't equal" earns; 2(a) MC > MB after the 4th tour earns as the reason; 1(e)/2(c)
comparing to the equilibrium/efficient quantity instead of MB and MC does not earn.
FRQ 1 (bagels) is answered on the graph builder with no curve shift: label the equilibrium, then mark the marginal
benefit and marginal cost of the 40th bagel, then typed parts on under- and overallocation. FRQ 2 (kayak tours) is
typed from a marginal benefit and marginal cost table. Parts are tagged with the 2.8 topics so scores count toward
topic mastery.

Matched by chapter and topic name (ids differ between local and live databases); every step is a
no-op once applied.

Revision ID: c5f9e3b7a2d4
Revises: b4e8d2a6f1c3
Create Date: 2026-12-07
"""
from alembic import op
import sqlalchemy as sa

revision = 'c5f9e3b7a2d4'
down_revision = 'b4e8d2a6f1c3'
branch_labels = None
depends_on = None

CHAPTER = '2.8 Allocative Efficiency'
AE = 'Allocative Efficiency Defined'
TOO = 'Producing Too Little or Too Much'

# Demand (MB) P = 16 − 0.1Q, Supply (MC) P = 1 + 0.15Q: equilibrium $10, 60.
# At 40: MB $12, MC $7. At 80: MB $8, MC $13.
BAGEL_GRAPH = {
    'x': {'max': 100, 'step': 10},
    'y': {'max': 16, 'step': 1, 'prefix': '$'},
    'curves': [{'id': 'D', 'a': 16, 'b': -0.1}, {'id': 'S', 'a': 1, 'b': 0.15}],
    'labels': {
        'axisY': ['Price', 'Quantity'],
        'axisX': ['Quantity', 'Price'],
        'curve': ['Demand', 'Supply'],
        'price': ['P_E', 'MB', 'MC'],
        'qty': ['Q_E', 'Q_1'],
    },
    'labelHelp': {'P_E': 'equilibrium price', 'MB': 'marginal benefit', 'MC': 'marginal cost',
                  'Q_E': 'equilibrium quantity', 'Q_1': 'another quantity'},
    'noShift': True,
    'derived': {
        'E0': {'cross': ['D', 'S'], 'desc': 'Equilibrium, where Demand crosses Supply'},
        'MB1': {'on': 'D', 'atP': 12, 'desc': 'Demand (marginal benefit) at 40 bagels'},
        'MC1': {'on': 'S', 'atP': 7, 'desc': 'Supply (marginal cost) at 40 bagels'},
    },
    'example': {
        'axes': {'x': 'Quantity', 'y': 'Price'},
        'curves': [
            {'id': 'D', 'base': 'D', 'a': 16, 'b': -0.1, 'label': 'Demand'},
            {'id': 'S', 'base': 'S', 'a': 1, 'b': 0.15, 'label': 'Supply'},
        ],
        'points': [{'q': 60, 'p': 10}, {'q': 40, 'p': 12}, {'q': 40, 'p': 7}],
        'priceLabels': {'10.00': 'P_E', '12.00': 'MB', '7.00': 'MC'},
        'qtyLabels': {'60.00': 'Q_E', '40.00': 'Q_1'},
        'shades': [],
        'nextId': 1,
    },
}

# The 4th tour is the only one where MB = MC ($11).
KAYAK_TABLE = {
    'type': 'table',
    'caption': 'Marginal benefit and marginal cost of kayak tours',
    'columns': ['Kayak tour', 'Marginal benefit', 'Marginal cost'],
    'rows': [['1st', '$20', '$5'],
             ['2nd', '$17', '$7'],
             ['3rd', '$14', '$9'],
             ['4th', '$11', '$11'],
             ['5th', '$8', '$13'],
             ['6th', '$5', '$15']],
}

# Parts: (label, topic, rewatch seconds, prompt, rubric, sample that earns, sample that does not, kind, check)
FRQS = [
    {
        'title': 'Bagels',
        'stem': 'The market for bagels in a town is perfectly competitive. The graph shows the daily market demand '
                'and supply curves for bagels. The demand curve is also the marginal benefit (MB) curve, and the '
                'supply curve is also the marginal cost (MC) curve.',
        'graph': BAGEL_GRAPH,
        'parts': [
            ('a', AE, 190,
             'Label both axes and both curves. Mark the equilibrium point, and label the equilibrium price P_E and '
             'the equilibrium quantity Q_E.',
             'Axes labeled Price and Quantity; the downward curve labeled Demand and the upward curve labeled '
             'Supply; the equilibrium ($10, 60) marked and labeled P_E and Q_E.',
             'All labels correct, with the point marked where the curves cross.',
             'Curves labeled the wrong way round, or Q_E placed at a quantity other than 60.',
             'graph', {'type': 'labels', 'axes': {'x': 'Quantity', 'y': 'Price'},
                       'curves': {'D': 'Demand', 'S': 'Supply'}, 'point': 'E0', 'price': 'P_E', 'qty': 'Q_E'}),
            ('b', TOO, 243,
             'Suppose only 40 bagels are produced and sold. Label the quantity 40 as Q_1. Mark the point on the '
             'demand curve at Q_1 and label its price MB.',
             'The point on Demand at 40 ($12) marked, its price labeled MB and its quantity labeled Q_1.',
             'Point at (40, $12) labeled MB and Q_1.',
             'Point on Supply, or MB placed at $10.',
             'graph', {'type': 'point', 'point': 'MB1', 'price': 'MB', 'qty': 'Q_1',
                       'where': 'on Demand at a quantity of 40', 'priceHint': 'The price on Demand at 40 is MB.'}),
            ('c', TOO, 243,
             'Mark the point on the supply curve at Q_1 and label its price MC.',
             'The point on Supply at 40 ($7) marked and its price labeled MC.',
             'Point at (40, $7) labeled MC.',
             'Point on Demand, or MC placed at $10.',
             'graph', {'type': 'point', 'point': 'MC1', 'price': 'MC',
                       'where': 'on Supply at a quantity of 40', 'priceHint': 'The price on Supply at 40 is MC.'}),
            ('d', TOO, 243,
             'At Q_1, is the market achieving allocative efficiency? Explain using marginal benefit and marginal '
             'cost.',
             'No, because marginal benefit is greater than marginal cost at 40 ($12 > $7); allocative efficiency '
             'needs MB = MC. The "no" and an MB vs MC comparison are both needed; the dollar amounts are not. Saying MB '
             'and MC are not equal ("MB and MC aren\'t equal there") is enough of a comparison and earns. '
             'Consistency: a comparison using the MB and MC the student marked in (b) and (c) earns. A reason with '
             'no MB/MC comparison ("because it isn\'t at equilibrium") does not earn the point.',
             'No. The 40th bagel\'s MB is $12 but its MC is only $7, so MB > MC.',
             '"No." (no reason), "No, because it isn\'t at equilibrium." or "Yes, because MB and MC are both on the '
             'graph."',
             'text', None),
            ('e', TOO, 303,
             'At Q_1, are resources overallocated or underallocated to bagel production? Explain.',
             'Underallocated (too few bagels are produced), because MB > MC: more bagels would add more benefit than '
             'they cost. The answer and the reason are both needed. "Too little is produced" with the reason also '
             'earns. A reason with no MB/MC comparison ("because 40 is less than the equilibrium quantity") does not earn '
             'the point.',
             'Underallocated. MB is bigger than MC, so making more bagels would be worth it.',
             '"Overallocated." or "Underallocated." (no reason)',
             'text', None),
            ('f', TOO, 327,
             'Suppose instead 80 bagels are produced and sold. Identify the marginal benefit and marginal cost of '
             'the 80th bagel, and state whether resources are overallocated or underallocated.',
             'MB $8, MC $13, and overallocated (too many bagels are produced). All three are needed. Swapping MB '
             'and MC does not earn the point.',
             'MB = $8, MC = $13, so resources are overallocated.',
             '"MB $13, MC $8, overallocated." (swapped) or "Overallocated." (no values)',
             'text', None),
            ('g', AE, 201,
             'Identify the allocatively efficient quantity of bagels. Explain.',
             '60, with a reason: at 60, MB = MC ($10), or 60 is the equilibrium quantity (equilibrium is '
             'allocatively efficient in a well-functioning market). The number and the reason are both needed. '
             "Consistency: the student's own Q_E from (a) earns.",
             '60. The 60th bagel\'s MB and MC are both $10.',
             '"60." (no reason) or "40, because MB is higher."',
             'text', None),
        ],
    },
    {
        'title': 'Kayak tours',
        'stem': 'The table shows the marginal benefit to consumers and the marginal cost to producers of each kayak '
                'tour sold in a lake town each day. The market for kayak tours is perfectly competitive.',
        'figure': KAYAK_TABLE,
        'parts': [
            ('a', AE, 221,
             'Identify the allocatively efficient number of kayak tours. Explain.',
             '4, because the 4th tour\'s marginal benefit equals its marginal cost ($11). The number and the reason '
             'are both needed. Explaining with the units around it also earns: after the 4th tour MC is greater than MB '
             '(each extra tour costs more than it is worth to buyers).',
             '4. MB and MC are both $11 for the 4th tour.',
             '"4." (no reason) or "1, because MB is highest."',
             'text', None),
            ('b', TOO, 269,
             'Suppose only 2 tours are sold. Should a 3rd tour be sold? Explain using marginal benefit and marginal '
             'cost.',
             'Yes, because the 3rd tour\'s MB ($14) is greater than its MC ($9). "Yes, because at 2 tours MB > MC '
             '($17 > $7), so too few are sold" also earns. The "yes" and an MB > MC comparison are both needed.',
             'Yes. The 3rd one is worth $14 to buyers and only costs $9 to make.',
             '"Yes." (no reason), "Yes, because people want more." (no MB/MC) or "No, because MC is rising."',
             'text', None),
            ('c', TOO, 358,
             'Suppose 6 tours are sold. Are resources overallocated or underallocated to kayak tours? Explain using '
             'the 6th tour.',
             'Overallocated, because the 6th tour\'s MC ($15) is greater than its MB ($5). The answer and the reason '
             'are both needed. "Too many tours are sold" with the reason also earns. Comparing to the efficient quantity '
             '("because 6 is more than the efficient 4") without the 6th tour\'s MC > MB does not earn the point.',
             'Overallocated. The 6th tour costs $15 to make but is only worth $5 to the buyer.',
             '"Underallocated." or "Overallocated." (no reason)',
             'text', None),
            ('d', AE, 385,
             'Explain why a perfectly competitive market for kayak tours, left on its own, would sell the '
             'allocatively efficient number of tours.',
             'The demand curve is the marginal benefit curve and the supply curve is the marginal cost curve, so '
             'where demand equals supply (equilibrium), MB = MC. Needs both links (demand = MB, supply = MC) or the '
             'direct statement that MB = MC at equilibrium. "Because the market reaches equilibrium" alone does not '
             'earn the point.',
             'Demand is marginal benefit and supply is marginal cost, so at equilibrium MB = MC.',
             '"Because the market reaches equilibrium." (no MB = MC) or "Because producers want to make a profit."',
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
