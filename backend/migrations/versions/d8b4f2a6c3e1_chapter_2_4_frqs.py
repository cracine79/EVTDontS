"""Chapter 2.4 FRQs: three FRQs, fourteen points

Approved in the "Chapter 2.4 FRQ Review" doc (2026-12-06); every open question kept as drafted. FRQ 1 (avocados) is
on the graph builder with both curves: students label equilibrium, shift supply left after a fertilizer price rise
(any amount), mark quantity supplied on their own S_2 at the old price, type whether there is a shortage, mark the
new equilibrium and type the comparison. FRQ 2 (tacos) is typed demand shifts; FRQ 3 (coffee) is typed supply shifts
plus working backward from a price and quantity change. Parts are tagged with the 2.4 topics so scores count toward
topic mastery.

Matched by chapter and topic name (ids differ between local and live databases); every step is a
no-op once applied.

Revision ID: d8b4f2a6c3e1
Revises: c7a3e9f1b4d2
Create Date: 2026-12-06
"""
from alembic import op
import sqlalchemy as sa

revision = 'd8b4f2a6c3e1'
down_revision = 'c7a3e9f1b4d2'
branch_labels = None
depends_on = None

CHAPTER = '2.4 Shifts to Supply and Demand'
DEMAND = 'Disequilibrium - Shifts to Demand'
SUPPLY = 'Disequilibrium - Shifts to Supply'

REASON_NOTE = ' The curve, the direction and the reason are all needed; a shift with no reason does not earn the point.'
BOTH_NOTE = ' Both directions (price and quantity) are needed.'

# Demand P = 16 − 0.1Q, Supply P = 4 + 0.1Q: equilibrium $10, 60. Example S_2 shifted up $4 (P = 8 + 0.1Q):
# quantity supplied at $10 is 20; new equilibrium $12, 40.
AVOCADO_GRAPH = {
    'x': {'max': 120, 'step': 10},
    'y': {'max': 16, 'step': 1, 'prefix': '$'},
    'curves': [{'id': 'D', 'a': 16, 'b': -0.1}, {'id': 'S', 'a': 4, 'b': 0.1}],
    'labels': {
        'axisY': ['Price', 'Quantity'],
        'axisX': ['Quantity', 'Price'],
        'curve': ['D', 'S_1', 'S_2', 'D_2'],
        'price': ['P_1', 'P_2'],
        'qty': ['Q_1', 'Q_2', 'Q_S', 'Q_D'],
    },
    'labelHelp': {'P_1': 'original equilibrium price', 'Q_1': 'original equilibrium quantity',
                  'P_2': 'new equilibrium price', 'Q_2': 'new equilibrium quantity',
                  'Q_S': 'quantity supplied', 'Q_D': 'quantity demanded', 'D': 'demand',
                  'D_2': 'new demand curve'},
    'shades': [],
    'derived': {
        'E0': {'cross': ['D', 'S'], 'desc': 'Original equilibrium, where D crosses S1'},
        'S2': {'shiftOf': 'S', 'dir': 'up', 'label': 'S_2'},
        'A': {'on': 'S2', 'atP': 10, 'desc': "The student's S2 at the original $10 price"},
        'E1': {'cross': ['D', 'S2'], 'desc': "New equilibrium, where D crosses the student's S2"},
    },
    'example': {
        'axes': {'x': 'Quantity', 'y': 'Price'},
        'curves': [
            {'id': 'D', 'base': 'D', 'a': 16, 'b': -0.1, 'label': 'D'},
            {'id': 'S', 'base': 'S', 'a': 4, 'b': 0.1, 'label': 'S_1'},
            {'id': 'c1', 'of': 'S', 'a': 8, 'b': 0.1, 'label': 'S_2'},
        ],
        'points': [{'q': 60, 'p': 10}, {'q': 20, 'p': 10}, {'q': 40, 'p': 12}],
        'priceLabels': {'10.00': 'P_1', '12.00': 'P_2'},
        'qtyLabels': {'60.00': 'Q_1', '20.00': 'Q_S', '40.00': 'Q_2'},
        'shades': [],
        'nextId': 2,
    },
}

# Parts: (label, topic, rewatch seconds, prompt, rubric, sample that earns, sample that does not, kind, check)
FRQS = [
    {
        'title': 'Avocados',
        'stem': 'The market for avocados in a city is perfectly competitive and is in equilibrium. The graph shows '
                'the weekly market demand and supply curves for avocados.',
        'graph': AVOCADO_GRAPH,
        'parts': [
            ('a', SUPPLY, 129,
             'Label both axes and both curves (D and S_1). Mark the equilibrium point, and label the equilibrium '
             'price P_1 and the equilibrium quantity Q_1.',
             'Axes labeled Price and Quantity; the downward curve labeled D and the upward curve labeled S_1; the '
             'equilibrium ($10, 60) marked and labeled P_1 and Q_1.',
             'All labels in place, with the point marked at 60 avocados and $10.',
             'Curves labeled the wrong way round, or Q_1 placed at a quantity other than 60.',
             'graph', {'type': 'labels', 'axes': {'x': 'Quantity', 'y': 'Price'},
                       'curves': {'D': 'D', 'S': 'S_1'}, 'point': 'E0', 'price': 'P_1', 'qty': 'Q_1'}),
            ('b', SUPPLY, 385,
             'The price of fertilizer, an input used to grow avocados, rises. Show the effect on the graph, and label '
             'the new curve S_2.',
             'Supply shifted to the left (up) by any amount, with the new curve labeled S_2.',
             'Any leftward shift of the supply curve, labeled S_2.',
             'Shifted to the right, or the demand curve shifted instead.',
             'graph', {'type': 'shift', 'curve': 'S2', 'label': 'S_2', 'baseName': 'S_1',
                       'msgs': {'wrongCurve': 'Fertilizer is an input, so it changes the cost of growing avocados. '
                                              'Shift S<sub>1</sub>, not D.',
                                'wrongDir': 'Fertilizer makes avocados more expensive to grow, so supply decreases: '
                                            'shift S<sub>1</sub> to the left.',
                                'ok': 'Supply shifted left and labeled S<sub>2</sub>.'}}),
            ('c', SUPPLY, 385,
             'Right after the shift, the price is still P_1. Mark the point on S_2 at P_1, and label the quantity '
             'supplied Q_S.',
             "The point on the student's own S_2 at $10 marked, with that quantity labeled Q_S.",
             'A point on S_2 at $10, with Q_S below it.',
             'Q_S placed at 60 (on S_1).',
             'graph', {'type': 'point', 'point': 'A', 'qty': 'Q_S', 'where': 'on S_2 at the price P_1'}),
            ('d', SUPPLY, 385,
             'At P_1, is there now a shortage or a surplus of avocados? Explain using quantity demanded and quantity '
             'supplied.',
             'A shortage, because at P_1 quantity demanded (still Q_1, 60) is greater than the new quantity supplied '
             '(Q_S). The name and the comparison of quantity demanded with quantity supplied are both needed; no '
             'number is required. "Shortage, because supply decreased" does not earn the point, because it does '
             'not compare the quantities. Consistency: judge the name from the quantity the student labeled Q_S '
             'and Q_1 on their graph: if their Q_S is greater than Q_1, "surplus" with that comparison earns the '
             'point.',
             'Shortage. At $10 buyers still want 60, but sellers now offer only 20.',
             '"Shortage, because supply decreased." (no quantities)',
             'text', None),
            ('e', SUPPLY, 385,
             'Mark the new equilibrium point, and label the new equilibrium price P_2 and the new equilibrium '
             'quantity Q_2.',
             "The point where D crosses the student's own S_2 marked, with that price labeled P_2 and that quantity "
             'labeled Q_2.',
             'A point where D crosses S_2, labeled P_2 and Q_2.',
             'P_2 placed where S_2 meets the old price.',
             'graph', {'type': 'point', 'point': 'E1', 'price': 'P_2', 'qty': 'Q_2',
                       'where': 'where D crosses S_2'}),
            ('f', SUPPLY, 385,
             'Compare the new equilibrium price and quantity with P_1 and Q_1.',
             'The equilibrium price rises and the equilibrium quantity falls (P_2 higher than P_1, Q_2 lower than '
             'Q_1).' + BOTH_NOTE + ' Consistency: if the student shifted S_1 to the right in (b), "price falls and '
             'quantity rises" earns the point.',
             'P_2 is higher than P_1 and Q_2 is lower than Q_1.',
             '"Price rises and quantity rises."',
             'text', None),
        ],
    },
    {
        'title': 'Tacos',
        'stem': 'The market for tacos sold by food trucks in a city is perfectly competitive and is in equilibrium. '
                'Tacos are a normal good.',
        'parts': [
            ('a', DEMAND, 129,
             'A new factory opens in the city, and incomes rise. Which curve shifts, and in which direction? Explain.',
             'Demand increases (shifts right), because tacos are a normal good, so higher incomes make buyers willing '
             'to buy more at every price. "Demand increases" and "demand shifts right" both name the shift. The '
             'reason must tie the higher income to tacos being a normal good (or to buyers wanting more tacos).'
             + REASON_NOTE,
             'Demand shifts right. Tacos are normal, so with more income people buy more of them.',
             '"Demand increases." (no reason), or "supply increases because more people work."',
             'text', None),
            ('b', DEMAND, 129,
             'Right after the shift in (a), the price is still at the original equilibrium. Is there a shortage or a '
             'surplus? Explain.',
             'A shortage, because at the original price quantity demanded is now greater than quantity supplied '
             '(buyers want more tacos than the trucks offer). The name and the reason are both needed. Consistency: '
             'if (a) said demand decreases, a surplus with quantity supplied greater than quantity demanded earns '
             'the point.',
             'Shortage. At the old price people now want more tacos than the trucks are selling.',
             '"Shortage." (no reason)',
             'text', None),
            ('c', DEMAND, 129,
             'What happens to the equilibrium price and the equilibrium quantity of tacos?',
             'Both rise.' + BOTH_NOTE + ' Consistency: if (a) said demand decreases, "both fall" earns the point; if '
             '(a) named a supply shift, the matching price and quantity directions earn it.',
             'Price and quantity both go up.',
             '"Price rises, quantity stays the same."',
             'text', None),
            ('d', DEMAND, 235,
             'Instead, the price of burritos, a substitute for tacos, falls. What happens to the equilibrium price '
             'and the equilibrium quantity of tacos? Explain.',
             'Both fall, because demand for tacos decreases (shifts left) as buyers switch to the cheaper burritos.'
             ' Both directions and the reason (demand for tacos decreases) are needed; directions with no reason do '
             'not earn the point.',
             'Burritos are cheaper, so people buy them instead and taco demand falls. Price and quantity of tacos '
             'both fall.',
             '"Price and quantity fall." (no reason), or "demand for tacos rises because burritos are cheaper."',
             'text', None),
        ],
    },
    {
        'title': 'Coffee',
        'stem': 'The market for coffee sold by coffee shops in a city is perfectly competitive and is in equilibrium.',
        'parts': [
            ('a', SUPPLY, 296,
             'The government lowers the minimum wage, so it costs less to hire baristas. Which curve shifts, and in '
             'which direction? Explain.',
             'Supply increases (shifts right), because the cost of production falls, so shops are willing to sell '
             'more at every price. "Supply increases" and "supply shifts right" both name the shift. The reason must '
             'be the lower cost of production (cheaper labor).' + REASON_NOTE,
             'Supply shifts right because labor is cheaper, so making coffee costs less.',
             '"Supply increases." (no reason), or "demand increases because workers have more money."',
             'text', None),
            ('b', SUPPLY, 296,
             'What happens to the equilibrium price and the equilibrium quantity of coffee?',
             'The price falls and the quantity rises.' + BOTH_NOTE + ' Consistency: if (a) said supply decreases, '
             '"price rises and quantity falls" earns the point; if (a) named a demand shift, the matching directions '
             'earn it.',
             'Price goes down, quantity goes up.',
             '"Both go up."',
             'text', None),
            ('c', SUPPLY, 385,
             'A year later, the equilibrium price of coffee rises and the equilibrium quantity falls. Assuming only '
             'one curve shifted, which curve shifted, and in which direction?',
             'Supply decreased (shifted left). The curve and the direction are both needed.',
             'Supply shifted left.',
             '"Demand decreased."',
             'text', None),
            ('d', SUPPLY, 385,
             'Identify one event that could have caused the change in (c).',
             'Any event that decreases the supply of coffee: several coffee shops close (fewer firms), the price of '
             'coffee beans or another input rises, wages rise, a tax on coffee shops, and similar supply shifters. '
             'An event that changes demand does not earn the point. Consistency: if (c) named a different shift, an '
             'event that causes that shift earns the point.',
             'Some coffee shops went out of business.',
             '"People stopped liking coffee." (a demand change)',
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
