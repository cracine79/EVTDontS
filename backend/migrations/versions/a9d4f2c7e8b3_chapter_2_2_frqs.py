"""Chapter 2.2 FRQs: two FRQs, eight points

Approved in the "2.2 Supply Introduced — FRQ Review" doc (2026-12-05). Owner answers: keep FRQ 1 as the seller-side
mirror of the 2.1 bubble tea FRQ; 1(c) needs numbers from the table; 2(a) "other bakers sell for $20" is enough
(identical product not required); the loss calculation was folded into 2(b); 2(c) needs the cost comparison. Both
FRQs are typed (no graph builder, owner's choice). Parts are tagged with the 2.2 topics so scores count toward topic
mastery.

Matched by chapter and topic name (ids differ between local and live databases); every step is a
no-op once applied.

Revision ID: a9d4f2c7e8b3
Revises: e4b7c1a9f3d6
Create Date: 2026-12-05
"""
from alembic import op
import sqlalchemy as sa

revision = 'a9d4f2c7e8b3'
down_revision = 'e4b7c1a9f3d6'
branch_labels = None
depends_on = None

CHAPTER = '2.2 Supply Introduced'
LAW = 'Supply and the Law of Supply'
READING = 'Reading Supply Curves and Market Supply'

WORK_NOTE = (' Writing the calculation with the numbers (for example 6 + 5 = 11) counts as work shown; '
             'dollar signs and labels are not required. A correct number with no work does not earn the point.')

# Market quantity supplied: $5 -> 2, $10 -> 7, $15 -> 11, $20 -> 15.
DOG_WALK_TABLE = {
    'type': 'table',
    'caption': 'Dog walks supplied per week',
    'columns': ['Price per walk', 'Maya', 'Theo'],
    'rows': [['$5', 2, 0],
             ['$10', 4, 3],
             ['$15', 6, 5],
             ['$20', 8, 7]],
}

# Parts: (label, topic, rewatch seconds, prompt, rubric, sample that earns, sample that does not, kind, check)
FRQS = [
    {
        'title': 'Dog walking',
        'stem': "Maya and Theo are the only two sellers of dog walks in a small town. The table shows each person's "
                'weekly supply schedule.',
        'figure': DOG_WALK_TABLE,
        'parts': [
            ('a', READING, 656,
             'Calculate the market quantity supplied at a price of $15. Show your work.',
             '11 walks, with 6 + 5 shown. Averaging the two sellers (5.5) does not earn the point.' + WORK_NOTE,
             '6 + 5 = 11 walks',
             '"5.5" (averaged the two sellers instead of adding)',
             'text', None),
            ('b', READING, 656,
             'The price falls from $15 to $10. Calculate the change in market quantity supplied. Show your work.',
             'Market quantity supplied falls by 4 walks: at $10 it is 4 + 3 = 7, and 11 − 7 = 4. The answer must '
             'say it falls (or write −4); "4" with no direction does not earn the point. Consistency: use the '
             "student's market quantity from (a), even when the student repeats the same method at $10 (a student "
             'who averaged in (a) and writes (4 + 3) / 2 = 3.5, 5.5 − 3.5 = 2, falls by 2 earns the point). '
             'Giving the two market quantities with the direction ("it falls from 11 to 7") also earns the point. '
             'Counting only one seller when the student added correctly in (a) (falls by 2) does not earn it.'
             + WORK_NOTE,
             'At $10 it is 4 + 3 = 7. 11 − 7 = 4, so it falls by 4 walks.',
             '"Falls by 2" (only counted Maya)',
             'text', None),
            ('c', LAW, 493,
             "Using numbers from the table, explain whether Theo's supply follows the law of supply.",
             'Yes, because as the price rises his quantity supplied rises (or as the price falls it falls), citing '
             'at least one pair of prices or quantities from his column. "He wants to make more money" or "he '
             'sells more when the price is higher" with no numbers from the table does not earn the point.',
             'Yes. When the price rises from $10 to $15, he does 5 walks instead of 3.',
             '"Yes, because he wants to make more money." (no numbers from the table)',
             'text', None),
            ('d', LAW, 456,
             'A classmate says, "When the price rose to $20, the supply of dog walks increased." Explain the '
             "classmate's mistake, using the terms supply and quantity supplied.",
             'Supply (the whole relationship between price and quantity supplied, the whole schedule) did not '
             'change; only quantity supplied rose. Both terms must be used correctly. A bare contrast such as "it was '
             'an increase in quantity supplied, not an increase in supply" earns the point; defining supply is not '
             'required. Saying only that supply did not increase, or only that quantity supplied rose, does not '
             'earn the point.',
             'Supply is the whole table, and that stayed the same. Only quantity supplied rose, from 11 to 15.',
             '"Supply didn\'t increase, the price did." (no quantity supplied)',
             'text', None),
        ],
    },
    {
        'title': "Ana's cakes",
        'stem': 'Ana is one of hundreds of home bakers in a city, all selling identical birthday cakes. Her oven fits '
                '10 cakes a week, and each of those 10 cakes costs her $15 to bake. Any cake beyond 10 must be baked '
                'in a rented kitchen, which raises the cost of each additional cake to $25. The market price of a '
                'cake is $20.',
        'parts': [
            ('a', LAW, 302,
             'Explain why Ana cannot sell her cakes for more than the $20 market price.',
             'Other bakers sell cakes for $20, so buyers would buy from them instead (no buyer pays more than the '
             'lowest price). Naming the identical product is not required; the answer must say other sellers offer '
             'the cake at $20 (or less) or that buyers would go to them. "Because the price is set by the market" '
             'with no reason why does not earn the point.',
             'Other bakers sell cakes for $20, so customers would just buy from them.',
             '"Because the price is set by the market." (no reason why)',
             'text', None),
            ('b', LAW, 543,
             'Explain whether Ana will bake more than 10 cakes a week at a price of $20.',
             'No, because each cake beyond 10 costs more ($25) than she receives ($20), so she would lose money '
             '($5) on it. The cost of an additional cake must be compared with the price, in numbers or in words '
             '("an extra cake costs more than she can sell it for"). "No, because her oven only fits 10 cakes" or '
             '"she would lose money" with no comparison does not earn the point.',
             "No. Every extra cake costs $25 but only sells for $20, so she'd lose $5 on each.",
             '"No, because her oven only fits 10 cakes." (no cost vs price comparison)',
             'text', None),
            ('c', LAW, 543,
             'The market price of cakes rises to $30. Explain what happens to the number of cakes Ana bakes each '
             'week.',
             'Ana bakes more than 10 cakes (her quantity supplied increases), because the $30 price now covers the '
             '$25 cost of each additional cake (she earns $5 on each). The direction and the cost comparison are '
             'both needed. "She bakes more because the price went up" with no cost comparison does not earn the '
             'point.',
             'She bakes more than 10, because now she earns $5 on each extra cake ($30 vs $25).',
             '"She bakes more because the price went up." (no cost comparison)',
             'text', None),
            ('d', LAW, 493,
             'Identify the economic law your answer to (c) illustrates, and state the shape of the supply curve it '
             'implies.',
             'The law of supply, and an upward-sloping supply curve. Both are needed.',
             'The law of supply. The supply curve slopes upward.',
             '"The law of demand, so the curve slopes down."',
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
