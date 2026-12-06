"""Chapter 2.3 FRQs: three FRQs, sixteen points

Approved in the "Chapter 2.3 FRQ Review" doc (2026-12-05); every open question kept as drafted except FRQ 3(a),
which requires quantity supplied = quantity demanded. After the grading test, 1(d) says the student's own Q_D/Q_S
labels win and 2(f) says "demand equals supply" does not earn. FRQ 1 (pumpkins) is on the graph builder with both curves
and no shift: students mark equilibrium, then the points on Supply and Demand at a $5 price, and type the shortage
and how the market adjusts. FRQ 2 (strawberries) is typed from a demand and supply schedule. FRQ 3 (winter coats)
is typed concepts about a surplus. Parts are tagged with the 2.3 topics so scores count toward topic mastery.

Matched by chapter and topic name (ids differ between local and live databases); every step is a
no-op once applied.

Revision ID: c7a3e9f1b4d2
Revises: b5e9d3a7c2f8
Create Date: 2026-12-05
"""
from alembic import op
import sqlalchemy as sa

revision = 'c7a3e9f1b4d2'
down_revision = 'b5e9d3a7c2f8'
branch_labels = None
depends_on = None

CHAPTER = '2.3 Supply and Demand in Equilibrium'
EQ = 'Equilibrium Price and Quantity'
SS = 'Surpluses and Shortages'
RETURN = 'How Markets Return to Equilibrium'

WORK_NOTE = (' Writing the calculation with the numbers (for example 90 − 30 = 60) counts as work shown; '
             'labels are not required. A correct number with no work does not earn the point.')
REASON_NOTE = ' The direction and the reason are both needed; a direction with no reason does not earn the point.'
QD_NOTE = (' The answer must be about quantities: "demand decreases" or "supply increases" does not earn the point, '
           'because those describe the curves shifting, and a price change moves along the curves.')

# Demand P = 14 − 0.1Q, Supply P = 2 + 0.1Q: equilibrium $8, 60. At $5, Q_S 30 and Q_D 90 (shortage 60).
PUMPKIN_GRAPH = {
    'x': {'max': 120, 'step': 10},
    'y': {'max': 16, 'step': 1, 'prefix': '$'},
    'curves': [{'id': 'D', 'a': 14, 'b': -0.1}, {'id': 'S', 'a': 2, 'b': 0.1}],
    'labels': {
        'axisY': ['Price', 'Quantity'],
        'axisX': ['Quantity', 'Price'],
        'curve': ['Demand', 'Supply'],
        'price': ['P_E', 'P_1'],
        'qty': ['Q_E', 'Q_D', 'Q_S'],
    },
    'labelHelp': {'P_E': 'equilibrium price', 'P_1': 'the $5 price', 'Q_E': 'equilibrium quantity',
                  'Q_D': 'quantity demanded', 'Q_S': 'quantity supplied'},
    'noShift': True,
    'shades': [],
    'derived': {
        'E0': {'cross': ['D', 'S'], 'desc': 'Equilibrium, where Demand crosses Supply'},
        'QS': {'on': 'S', 'atP': 5, 'desc': 'Supply at the $5 price'},
        'QD': {'on': 'D', 'atP': 5, 'desc': 'Demand at the $5 price'},
    },
    'example': {
        'axes': {'x': 'Quantity', 'y': 'Price'},
        'curves': [
            {'id': 'D', 'base': 'D', 'a': 14, 'b': -0.1, 'label': 'Demand'},
            {'id': 'S', 'base': 'S', 'a': 2, 'b': 0.1, 'label': 'Supply'},
        ],
        'points': [{'q': 60, 'p': 8}, {'q': 30, 'p': 5}, {'q': 90, 'p': 5}],
        'priceLabels': {'8.00': 'P_E', '5.00': 'P_1'},
        'qtyLabels': {'60.00': 'Q_E', '30.00': 'Q_S', '90.00': 'Q_D'},
        'shades': [],
        'nextId': 1,
    },
}

STRAWBERRY_TABLE = {
    'type': 'table',
    'caption': 'Weekly demand and supply of strawberries',
    'columns': ['Price per pint', 'Quantity demanded (pints)', 'Quantity supplied (pints)'],
    'rows': [['$5', '300', '900'],
             ['$4', '400', '700'],
             ['$3', '500', '500'],
             ['$2', '600', '300'],
             ['$1', '700', '100']],
}

# Parts: (label, topic, rewatch seconds, prompt, rubric, sample that earns, sample that does not, kind, check)
FRQS = [
    {
        'title': 'Pumpkins',
        'stem': 'The market for pumpkins in a town is perfectly competitive. The graph shows the weekly market '
                'demand and supply curves for pumpkins.',
        'graph': PUMPKIN_GRAPH,
        'parts': [
            ('a', EQ, 107,
             'Label both axes and both curves. Mark the equilibrium point, and label the equilibrium price P_E and '
             'the equilibrium quantity Q_E.',
             'Axes labeled Price and Quantity; the downward curve labeled Demand and the upward curve labeled '
             'Supply; the equilibrium ($8, 60) marked and labeled P_E and Q_E.',
             'All labels correct, with the point marked where the curves cross.',
             'Curves labeled the wrong way round, or Q_E placed at a quantity other than 60.',
             'graph', {'type': 'labels', 'axes': {'x': 'Quantity', 'y': 'Price'},
                       'curves': {'D': 'Demand', 'S': 'Supply'}, 'point': 'E0', 'price': 'P_E', 'qty': 'Q_E'}),
            ('b', SS, 289,
             'The price of pumpkins is $5. Mark the point on the supply curve at this price. Label the price P_1 '
             'and the quantity supplied Q_S.',
             'The point on Supply at $5 is marked, with the price labeled P_1 and the quantity labeled Q_S (30).',
             'Marks (30, $5) on Supply, labels $5 P_1 and 30 Q_S.',
             'Marks the point on Demand and labels 90 Q_S.',
             'graph', {'type': 'point', 'point': 'QS', 'price': 'P_1', 'qty': 'Q_S',
                       'where': 'on Supply at the $5 price', 'priceHint': 'The $5 price is P_1.'}),
            ('c', SS, 289,
             'Mark the point on the demand curve at P_1. Label the quantity demanded Q_D.',
             'The point on Demand at $5 is marked, with the quantity labeled Q_D (90).',
             'Marks (90, $5) on Demand and labels 90 Q_D.',
             'Labels 60 Q_D (the equilibrium quantity).',
             'graph', {'type': 'point', 'point': 'QD', 'qty': 'Q_D', 'where': 'on Demand at the $5 price'}),
            ('d', SS, 289,
             'At a price of $5, is there a shortage or a surplus? Calculate its size. Show your work.',
             'A shortage of 60 pumpkins: Q_D − Q_S, 90 − 30 = 60. The name, the number and the subtraction are all '
             'needed. Consistency: use the quantities the student labeled Q_D and Q_S in the points they marked (not '
             'the computed curve values), even if a label is in the wrong place, and judge the name from those '
             'labels: Q_D greater than Q_S is a shortage, Q_S greater than Q_D is a surplus. For example, a student '
             'whose graph labels 90 as Q_S and 30 as Q_D and writes "surplus, 90 − 30 = 60" earns the point. When '
             'the graph labels Q_S at 30 and Q_D at 90, using the equilibrium quantity (60 − 30 or 90 − 60) does '
             'not earn it.' + WORK_NOTE,
             'Shortage. 90 − 30 = 60 pumpkins.',
             '"Surplus of 60" (wrong name), or "shortage of 60" with no work.',
             'text', None),
            ('e', RETURN, 289,
             'Explain what will happen to the price of pumpkins.',
             'The price rises, because the shortage (quantity demanded greater than quantity supplied) puts upward '
             'pressure on price. The reason must name the shortage or say buyers want more than sellers offer. '
             'Consistency: if (d) said there is a surplus, "falls" with the surplus reason earns the point.'
             + REASON_NOTE,
             "It rises. There's a shortage, so people want more pumpkins than there are, which pushes the price up.",
             '"It rises to equilibrium." (no reason)',
             'text', None),
            ('f', RETURN, 352,
             'As the price changes in (e), what happens to quantity demanded and quantity supplied? Explain how the '
             'market reaches equilibrium.',
             'Quantity demanded falls and quantity supplied rises until they are equal (at $8 and 60, though the '
             'numbers are not required). Both directions and that they end up equal are needed. Consistency: if (e) '
             'said the price falls, quantity demanded rises and quantity supplied falls earns the point.' + QD_NOTE,
             "QD goes down and QS goes up until they're both 60 at $8.",
             '"Demand decreases and supply increases."',
             'text', None),
        ],
    },
    {
        'title': 'Strawberries',
        'stem': "The market for strawberries at a farmers' market is perfectly competitive. The table shows the "
                'weekly demand and supply schedules.',
        'figure': STRAWBERRY_TABLE,
        'parts': [
            ('a', EQ, 107,
             'Identify the equilibrium price and quantity. Explain using the table.',
             '$3 and 500 pints, because quantity demanded equals quantity supplied (both 500) at $3. Both numbers '
             'and the reason are needed; "$3 and 500" with no explanation does not earn the point.',
             '$3 and 500, since QD and QS are both 500 there.',
             '"$3, 500." (no reason)',
             'text', None),
            ('b', SS, 289,
             'At a price of $2, is there a shortage or a surplus? Calculate its size. Show your work.',
             'A shortage of 300 pints: 600 − 300 = 300. The name, the number and the subtraction are all needed.'
             + WORK_NOTE,
             'Shortage: 600 − 300 = 300 pints.',
             '"Surplus of 300" (wrong name)',
             'text', None),
            ('c', RETURN, 289,
             'At a price of $2, what will happen to the price? Explain.',
             'The price rises, because the shortage puts upward pressure on price (buyers want more than sellers '
             'offer). Naming the shortage is enough of a reason. Consistency: if (b) said there is a surplus, "falls" '
             'with the surplus reason earns the point.'
             + REASON_NOTE,
             'It rises, because buyers want 600 but only 300 are for sale.',
             '"It rises." (no reason)',
             'text', None),
            ('d', SS, 192,
             'At a price of $5, is there a shortage or a surplus? Calculate its size. Show your work.',
             'A surplus of 600 pints: 900 − 300 = 600. The name, the number and the subtraction are all needed.'
             + WORK_NOTE,
             'Surplus, 900 − 300 = 600.',
             '"Surplus of 600" (no work)',
             'text', None),
            ('e', SS, 192,
             'At a price of $5, how many pints are bought? Explain.',
             '300 pints, because buyers only want 300 at $5; the rest goes unsold. The number and the reason are '
             'both needed. 900 does not earn the point.',
             '300. Sellers bring 900 but buyers only want 300, so 600 are left over.',
             '"900, because that\'s how many are supplied."',
             'text', None),
            ('f', RETURN, 352,
             'Starting at $5, sellers keep lowering the price. Explain why the price stops falling once it reaches '
             '$3.',
             'At $3 quantity demanded equals quantity supplied, so the surplus is gone and there is no more downward '
             'pressure on price. The answer must say quantity demanded equals quantity supplied at $3 (or that there '
             'is no surplus left); "because $3 is the equilibrium" alone does not earn the point, and neither does '
             '"demand equals supply" (it must be about the quantities). Consistency: if (a) '
             'named a different equilibrium price, the same reason earns the point.',
             "At $3 QD = QS = 500, so there's no surplus left to push the price down.",
             '"Because $3 is the equilibrium." (no reason)',
             'text', None),
        ],
    },
    {
        'title': 'Winter coats',
        'stem': 'A clothing store in a perfectly competitive market sells winter coats for $120. Every week, more '
                'coats arrive from the factory than customers buy, and unsold coats are piling up in the stockroom.',
        'parts': [
            ('a', EQ, 107,
             'Define market equilibrium.',
             'The price at which quantity supplied equals quantity demanded. The answer must say quantity supplied '
             'equals quantity demanded; "where supply equals demand" or "when the market is balanced" does not earn '
             'the point.',
             'When the price makes QS equal QD.',
             '"Where supply equals demand."',
             'text', None),
            ('b', SS, 192,
             'Is there a shortage or a surplus of coats? Is $120 above or below the equilibrium price?',
             'A surplus, and $120 is above the equilibrium price. Both are needed.',
             'Surplus, so $120 is above equilibrium.',
             '"Surplus, below equilibrium."',
             'text', None),
            ('c', RETURN, 197,
             'What will happen to the price of coats? Explain.',
             'The price falls, because the surplus puts downward pressure on price (stores cut prices to sell the '
             'unsold coats). Naming the surplus is enough of a reason. Consistency: if (b) said there is a shortage, '
             '"rises" with the shortage reason earns the point.' + REASON_NOTE,
             'It falls. The store has too many coats, so it lowers the price to sell them.',
             '"It falls." (no reason)',
             'text', None),
            ('d', RETURN, 352,
             'Explain how the price change in (c) brings the market back to equilibrium. Refer to quantity demanded '
             'and quantity supplied.',
             'Quantity demanded rises and quantity supplied falls until they are equal. Both directions and that '
             'they end up equal are needed. Consistency: if (c) said the price rises, quantity demanded falls and '
             'quantity supplied rises earns the point.' + QD_NOTE,
             'Lower prices make people buy more coats (QD rises) and the factory make fewer (QS falls) until they '
             'match.',
             '"Demand goes up and supply goes down."',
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
