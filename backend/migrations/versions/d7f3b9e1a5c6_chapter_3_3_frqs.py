"""Chapter 3.3 FRQs: three FRQs, eleven points

Approved in the "Chapter 3.3 FRQ Review" doc (2026-12-04); rubric lines for 1(c), 1(d), 2(c) and 3(c)
loosened after the owner scored the grading test answers. One point per part; parts are
tagged with the 3.3 topics so scores count toward topic mastery. FRQ 2 carries its demand schedule as a
table figure.

Matched by chapter and topic name (ids differ between local and live databases); every step is a
no-op once applied.

Revision ID: d7f3b9e1a5c6
Revises: c5e1a7d3f9b2
Create Date: 2026-12-04
"""
from alembic import op
import sqlalchemy as sa

revision = 'd7f3b9e1a5c6'
down_revision = 'c5e1a7d3f9b2'
branch_labels = None
depends_on = None

CHAPTER = '3.3 PED and Total Revenue'
CALC = 'Calculating Total Revenue'
PREDICT = 'Predicting Revenue from Elasticity'

WHY_NOTE = (' Naming the correct elasticity with the direction of total revenue earns the point (comparing '
            'the two percentage changes is better but not required). A reason without elasticity, such as only '
            'the higher/lower price or more/fewer sales, does not earn the point.')
GIVEN_NOTE = (' The elasticity is given, so naming it ("because demand is inelastic/elastic") with the correct '
              'direction earns the point. The direction alone, or a reason that ignores elasticity, does not.')

FRQS = [
    {
        'title': 'Movie theater ticket prices',
        'stem': 'A movie theater sells 400 tickets a night at a price of $10 per ticket. The theater raises its '
                'price to $12 per ticket and now sells 360 tickets a night.',
        'parts': [
            ('a', CALC, 49,
             'Calculate the theater\'s total revenue at a price of $10. Show your work.',
             '$4,000, with price × quantity ($10 × 400) shown. A correct number with no work does not earn '
             'the point.',
             '$10 × 400 = $4,000',
             '"$4,000" with no work'),
            ('b', CALC, 151,
             'Calculate the price elasticity of demand coefficient for tickets when the price rises from $10 '
             'to $12. Show your work.',
             '0.5, with %ΔQd ÷ %ΔP (10% ÷ 20%) shown. A negative answer (-0.5) also earns the point. Flipping '
             'the ratio (20% ÷ 10% = 2) does not.',
             'Price rose 20% and quantity fell 10%, so PED = 10% ÷ 20% = 0.5',
             '"20 ÷ 10 = 2" (flipped the ratio)'),
            ('c', CALC, 170,
             'Calculate the theater\'s total revenue at a price of $12, and state whether total revenue '
             'increased or decreased. Show your work.',
             '$4,320, with work shown, and a statement that total revenue increased (from $4,000). The work can '
             'be $12 × 360 or a calculation that uses $4,320 (e.g. $4,320 − $4,000 = $320 increase). Both the '
             'work and the direction are needed.',
             '$12 × 360 = $4,320, so total revenue increased by $320',
             '"$12 × 360 = $4,320" with no direction stated'),
            ('d', PREDICT, 192,
             'Explain why total revenue changed the way it did, even though the theater sold fewer tickets.',
             'Demand is inelastic: the percentage increase in price (20%) is larger than the percentage '
             'decrease in quantity demanded (10%), so the higher price outweighs the lost sales.' + WHY_NOTE +
             ' If part (c) said total revenue decreased, an explanation consistent with that answer earns the '
             'point.',
             'Demand is inelastic. Price went up 20% but ticket sales fell only 10%, so the bigger price more '
             'than made up for the fewer tickets.',
             '"Because the theater charged a higher price." (no comparison of the two changes)'),
        ],
    },
    {
        'title': 'Taco truck price cut',
        'stem': 'The table shows the number of tacos a food truck sells per day at two prices. The truck '
                'currently charges $5 per taco.',
        'figure': {'type': 'table', 'columns': ['Price per taco', 'Tacos sold per day'],
                   'rows': [['$5', '300'], ['$4', '450']]},
        'parts': [
            ('a', CALC, 313,
             'Is demand for tacos elastic or inelastic when the price falls from $5 to $4? Explain.',
             'Elastic, because the 50% increase in quantity demanded is larger than the 20% decrease in price, '
             'or because PED = 2.5, which is greater than 1. The reason must compare the two percentage changes '
             'or compare PED to 1.',
             'Elastic: price falls 20% but quantity demanded rises 50%, so PED = 2.5, which is greater than 1.',
             '"Elastic, because they sell a lot more tacos." (no comparison)'),
            ('b', CALC, 421,
             'Calculate the change in the truck\'s daily total revenue if it lowers its price from $5 to $4. '
             'Show your work.',
             'An increase of $300, with $5 × 300 = $1,500 and $4 × 450 = $1,800 shown. Giving only the new '
             'total revenue ($1,800) instead of the change does not earn the point.',
             'Before: $5 × 300 = $1,500. After: $4 × 450 = $1,800. Total revenue rises by $300.',
             '"$1,800" (new total revenue, not the change)'),
            ('c', PREDICT, 463,
             'The truck\'s owner says, "If we cut our price, we earn less on every taco, so our total revenue '
             'will fall." Explain why the owner is wrong.',
             'Demand is elastic, so the percentage increase in quantity demanded is larger than the percentage '
             'decrease in price, and total revenue rises.' + WHY_NOTE + ' If part (a) said inelastic, an '
             'answer consistent with that earns the point.',
             'Demand is elastic. The price falls 20% but the truck sells 50% more tacos, so the extra sales '
             'more than make up for the lower price and total revenue goes up.',
             '"The owner is wrong because more people will buy tacos." (no comparison of the two changes)'),
        ],
    },
    {
        'title': 'Bus fares and ski lift tickets',
        'stem': 'The price elasticity of demand coefficient for city bus rides in Springfield is 0.3. The price '
                'elasticity of demand coefficient for lift tickets at Peak Ski Resort is 1.8.',
        'parts': [
            ('a', PREDICT, 192,
             'The city raises the bus fare. Will the bus system\'s total revenue increase, decrease or stay the '
             'same? Explain.',
             'Increase, because demand is inelastic (0.3 is less than 1), so quantity demanded falls by a '
             'smaller percentage than price rises.' + GIVEN_NOTE,
             'Increase. Demand is inelastic (0.3 < 1), so riders cut back by a smaller percentage than the '
             'fare rises.',
             '"Increase, because the fare is higher." (no elasticity reason)'),
            ('b', PREDICT, 377,
             'Peak Ski Resort raises the price of a lift ticket. Will the resort\'s total revenue increase, '
             'decrease or stay the same? Explain.',
             'Decrease, because demand is elastic (1.8 is greater than 1), so quantity demanded falls by a '
             'larger percentage than price rises.' + GIVEN_NOTE,
             'Decrease. Demand is elastic, so skiers cut back by a larger percentage than the price rises.',
             '"Increase, because each ticket brings in more money." (wrong direction)'),
            ('c', PREDICT, 450,
             'The resort\'s manager wants to increase total revenue from lift tickets. Should the resort raise '
             'or lower its price? Explain.',
             'Lower the price, because demand is elastic, so quantity demanded rises by a larger percentage '
             'than price falls.' + GIVEN_NOTE + ' If part (b) said total revenue would increase, "raise the '
             'price" earns the point when it follows from that answer, even if it only points back to part (b).',
             'Lower it. Demand is elastic (1.8 > 1), so a price cut brings in proportionally more skiers and '
             'total revenue rises.',
             '"Raise the price, so it earns more per ticket." (wrong direction)'),
            ('d', PREDICT, 377,
             'A different firm raises the price of its product by 10%, and its total revenue falls. Is demand '
             'for the firm\'s product elastic or inelastic? Explain.',
             'Elastic, because total revenue fell, so quantity demanded must have fallen by more than 10% (a '
             'larger percentage than the price rise). Restating that total revenue fell without comparing the '
             'two percentage changes does not earn the point.',
             'Elastic. If total revenue fell after a 10% price rise, quantity demanded must have fallen by more '
             'than 10%.',
             '"Elastic, because total revenue fell." (no comparison of the two changes)'),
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
                         sa.column('title'), sa.column('stem'), sa.column('figure', sa.JSON()))

    for order, frq in enumerate(FRQS, start=1):
        exists = conn.execute(sa.text("SELECT id FROM frq WHERE chapter_id = :c AND title = :t"),
                              {'c': chapter_id, 't': frq['title']}).scalar()
        if exists:
            continue
        frq_id = conn.execute(frq_table.insert().values(
            chapter_id=chapter_id, order=order, title=frq['title'], stem=frq['stem'],
            figure=frq.get('figure')).returning(frq_table.c.id)).scalar()
        for p_order, (label, topic, start, prompt, rubric, full, miss) in enumerate(frq['parts'], start=1):
            conn.execute(sa.text(
                'INSERT INTO frq_part (frq_id, topic_id, "order", label, prompt, rubric, sample_full, '
                'sample_miss, video_start) VALUES (:f, :t, :o, :l, :p, :r, :sf, :sm, :v)'),
                {'f': frq_id, 't': topics[topic], 'o': p_order, 'l': label, 'p': prompt, 'r': rubric,
                 'sf': full, 'sm': miss, 'v': start})


def downgrade():
    pass
