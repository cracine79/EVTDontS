"""Chapter 2.1 FRQs: two FRQs, ten points

Approved in the "2.1 Demand Introduced — FRQ review" doc (2026-12-05), every open question kept as drafted. Both FRQs
are typed (no graph builder; the owner judged 2.1 too thin for a graph question). FRQ 1 (bubble tea) builds market
demand from a two-buyer table; FRQ 2 (bananas and apples) covers the income and substitution effects. Parts are
tagged with the 2.1 topics so scores count toward topic mastery.

Matched by chapter and topic name (ids differ between local and live databases); every step is a
no-op once applied.

Revision ID: d2a8f4c6e1b7
Revises: c3f7a9e1d5b8
Create Date: 2026-12-05
"""
from alembic import op
import sqlalchemy as sa

revision = 'd2a8f4c6e1b7'
down_revision = 'c3f7a9e1d5b8'
branch_labels = None
depends_on = None

CHAPTER = '2.1 Demand Introduced'
LAW = 'Demand and the Law of Demand'
READING = 'Reading Demand Curves and Market Demand'

WORK_NOTE = (' Writing the calculation with the numbers (for example 4 + 5 = 9) counts as work shown; '
             'dollar signs and labels are not required. A correct number with no work does not earn the point.')

# Market quantity demanded: $2 -> 14, $4 -> 9, $6 -> 5, $8 -> 1.
BUBBLE_TEA_TABLE = {
    'type': 'table',
    'caption': 'Cups of bubble tea demanded per week',
    'columns': ['Price per cup', 'Jun', 'Lia'],
    'rows': [['$2', 6, 8],
             ['$4', 4, 5],
             ['$6', 2, 3],
             ['$8', 0, 1]],
}

# Parts: (label, topic, rewatch seconds, prompt, rubric, sample that earns, sample that does not, kind, check)
FRQS = [
    {
        'title': 'Bubble tea',
        'stem': "Jun and Lia are the only two buyers of bubble tea in a small town. The table shows each person's "
                'weekly demand schedule.',
        'figure': BUBBLE_TEA_TABLE,
        'parts': [
            ('a', READING, 978,
             'Calculate the market quantity demanded at a price of $4. Show your work.',
             '9 cups, with 4 + 5 shown. Averaging the two buyers (4.5) does not earn the point.' + WORK_NOTE,
             '4 + 5 = 9 cups',
             '"4.5" (averaged the two buyers instead of adding)',
             'text', None),
            ('b', READING, 978,
             'The price rises from $4 to $6. Calculate the change in market quantity demanded. Show your work.',
             'Market quantity demanded falls by 4 cups: at $6 it is 2 + 3 = 5, and 9 − 5 = 4. The answer must say '
             'it falls (or write −4); "4" with no direction does not earn the point. Consistency: use the '
             "student's market quantity from (a), even when the student repeats the same method at $6 (a student "
             'who averaged in (a) and writes (2 + 3) / 2 = 2.5, 4.5 − 2.5 = 2, falls by 2 earns the point). '
             'Giving the two market quantities with the direction ("it falls from 9 to 5") also earns the point. '
             'Counting only one buyer when the student added correctly in (a) (falls '
             'by 2) does not earn it.'
             + WORK_NOTE,
             'At $6 it is 2 + 3 = 5. 9 − 5 = 4, so it falls by 4 cups.',
             '"Falls by 2" (only counted Jun)',
             'text', None),
            ('c', LAW, 382,
             "Using numbers from the table, explain whether Lia's demand follows the law of demand.",
             'Yes, because as the price rises her quantity demanded falls (or as the price falls it rises), citing at '
             'least one pair of prices or quantities from her column. "She buys less when it is expensive" with no '
             'numbers from the table does not earn the point.',
             'Yes. When the price rises from $2 to $4, she buys 5 cups instead of 8.',
             '"Yes, because she buys less when it\'s expensive." (no numbers from the table)',
             'text', None),
            ('d', LAW, 528,
             'A classmate says, "When the price rose to $6, the demand for bubble tea fell." Explain the classmate\'s '
             'mistake, using the terms demand and quantity demanded.',
             'Demand (the whole relationship between price and quantity, the whole schedule) did not change; only '
             'quantity demanded fell. Both terms must be used correctly. Saying only that demand did not fall, or '
             'only that quantity demanded fell, does not earn the point.',
             'Demand is the whole table, and that stayed the same. Only quantity demanded fell, from 9 to 5.',
             '"Demand didn\'t fall, the price rose." (no quantity demanded)',
             'text', None),
        ],
    },
    {
        'title': 'Bananas and apples',
        'stem': "Kai spends $30 a week on fruit and buys only bananas and apples. Apples cost $2 per pound. The price "
                "of bananas falls from $2 per pound to $1 per pound. Kai's income does not change.",
        'parts': [
            ('a', LAW, 382,
             'According to the law of demand, what happens to the quantity of bananas Kai buys?',
             'The quantity of bananas Kai buys (quantity demanded) increases. "Demand for bananas increases" does '
             'not earn the point: a price change changes quantity demanded, not demand.',
             'He buys more bananas.',
             '"Demand for bananas falls because they are worth less."',
             'text', None),
            ('b', LAW, 430,
             'Calculate the greatest number of pounds of bananas Kai could buy with his $30 before and after the '
             'price change. Show your work.',
             '15 pounds before and 30 pounds after, with $30 ÷ $2 and $30 ÷ $1 shown. Both numbers are needed.'
             + WORK_NOTE,
             '30 / 2 = 15 before, 30 / 1 = 30 after.',
             '"15 and 30" (no work)',
             'text', None),
            ('c', LAW, 430,
             "Kai's nominal income is still $30. Explain what happened to his real income.",
             'Real income increased, because the same $30 now buys more (its purchasing power rose). Saying only '
             'that his purchasing power increased earns the point. "Real income stayed the same because he still '
             'earns $30" or "real income rose because he earns more money" does not earn it.',
             'His real income went up. The same $30 buys twice as many bananas.',
             '"His real income stayed the same because he still earns $30."',
             'text', None),
            ('d', LAW, 430,
             'Identify the effect described in (c).',
             'The income effect.',
             'The income effect',
             '"The substitution effect"',
             'text', None),
            ('e', LAW, 476,
             'Calculate the opportunity cost of 1 pound of bananas, in pounds of apples, before and after the price '
             'change. Show your work.',
             '1 pound of apples before ($2 ÷ $2) and 0.5 pound of apples after ($1 ÷ $2). Both numbers are needed. '
             'The ratio flipped (2 pounds of apples after) does not earn the point. Work must be shown for both '
             'values: a bare 1 for "before" does not earn it, even with the "after" work shown.' + WORK_NOTE,
             'Before: 2 / 2 = 1 lb of apples. After: 1 / 2 = 0.5 lb of apples.',
             '"Before 1 lb of apples, after 2 lb of apples" (ratio flipped)',
             'text', None),
            ('f', LAW, 476,
             'Identify the effect shown by your answer to (e), and explain how it leads Kai to buy more bananas.',
             'The substitution effect: bananas are now cheaper relative to apples (their opportunity cost in apples '
             'fell), so Kai buys bananas in place of some apples. The name and the explanation are both needed; '
             '"substitution effect, because bananas are cheaper" with no comparison to apples does not earn the '
             'point.',
             'Substitution effect. Bananas now cost only half a pound of apples, so he switches some of his apple '
             'buying to bananas.',
             '"Substitution effect, because bananas are cheaper." (no comparison to apples)',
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
