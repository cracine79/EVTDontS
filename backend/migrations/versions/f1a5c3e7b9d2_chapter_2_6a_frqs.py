"""Chapter 2.6a FRQs: two FRQs, eight points

Approved in the "Chapter 2.6a FRQ Review" doc (2026-12-06): 1(b) stays strict ("he gets full" alone does not earn);
1(d) also accepts "falls by 4"; 2(a) accepts money vs happiness; 2(c) asks for an explanation; 2(d) uses the diminishing-marginal-benefit prompt.
Both FRQs are typed and built on a table figure: FRQ 1 (lemonade) is a marginal utility table for a free good,
FRQ 2 (smoothies) a marginal benefit table. Parts are tagged with the 2.6a topics so scores count toward topic
mastery.

Matched by chapter and topic name (ids differ between local and live databases); every step is a
no-op once applied.

Revision ID: f1a5c3e7b9d2
Revises: e2c6a9f4b7d1
Create Date: 2026-12-06
"""
from alembic import op
import sqlalchemy as sa

revision = 'f1a5c3e7b9d2'
down_revision = 'e2c6a9f4b7d1'
branch_labels = None
depends_on = None

CHAPTER = '2.6a Marginal Utility, Marginal Benefit, and Demand'
MU = 'Marginal Utility'
MB = 'Marginal Benefit and Demand'

WORK_NOTE = (' Writing the calculation with the numbers (for example 30 + 24 + 16 = 70) counts as work shown; '
             'labels are not required. A correct number with no work does not earn the point.')

# Total utility: 30, 54, 70, 78, 74.
LEMONADE_TABLE = {
    'type': 'table',
    'caption': "Leo's marginal utility from lemonade",
    'columns': ['Glass', 'Marginal utility (utils)'],
    'rows': [['1st', '30'], ['2nd', '24'], ['3rd', '16'], ['4th', '8'], ['5th', '−4']],
}

SMOOTHIE_TABLE = {
    'type': 'table',
    'caption': "Nia's weekly marginal benefit from smoothies",
    'columns': ['Smoothie', 'Marginal benefit'],
    'rows': [['1st', '$7'], ['2nd', '$5'], ['3rd', '$4'], ['4th', '$2'], ['5th', '$1']],
}

# Parts: (label, topic, rewatch seconds, prompt, rubric, sample that earns, sample that does not, kind, check)
FRQS = [
    {
        'title': 'Lemonade',
        'stem': "At a school fair, lemonade is free. The table shows Leo's marginal utility from each glass of "
                'lemonade he drinks.',
        'figure': LEMONADE_TABLE,
        'parts': [
            ('a', MU, 557,
             "Calculate Leo's total utility from drinking 3 glasses of lemonade. Show your work.",
             '70 utils, with work (30 + 24 + 16). The number and the work are both needed.' + WORK_NOTE,
             '30 + 24 + 16 = 70 utils',
             '"70" (no work), or "16" (the third glass only).',
             'text', None),
            ('b', MU, 494,
             "Does Leo's marginal utility show the law of diminishing marginal utility? Explain.",
             'Yes, because each additional glass adds less utility than the one before (marginal utility falls as he '
             'drinks more, for example 30, then 24, then 16). "Yes" and that reason are both needed. A reason that '
             'never says the extra utility from each glass falls (for example "because he gets full" or "because he '
             'gets sick of it" on its own) does not earn the point.',
             'Yes. Each glass gives him less extra satisfaction: 30, then 24, then 16.',
             '"Yes, because he gets full." or "Yes, total utility goes down."',
             'text', None),
            ('c', MU, 630,
             'How many glasses should Leo drink to maximize his total utility? Explain.',
             '4, because the marginal utility of each of the first four glasses is positive (each adds to his total '
             'utility), while the 5th glass has negative marginal utility (it would lower his total utility). The '
             'number and the reason are both needed. Showing that total utility is highest at 4 glasses (78 utils) '
             'also counts as the reason.',
             '4. The first four all add to his happiness, but the fifth has negative marginal utility.',
             '"5, because that\'s all the lemonade." or "1, because the first glass has the most utility."',
             'text', None),
            ('d', MU, 614,
             'If Leo drinks a 5th glass, what happens to his total utility? Calculate the new total.',
             'Total utility falls, from 78 to 74 utils. Either the new total with work (for example 78 − 4 = 74, or '
             '30 + 24 + 16 + 8 − 4 = 74) or the size of the fall ("it falls by 4 utils", read from the table) earns '
             'the point. "It falls" with no number does not earn the point, and 74 with no work does not earn it.',
             'It falls to 74 utils: 30 + 24 + 16 + 8 − 4 = 74.',
             '"It goes down." (no number), or "It rises to 82."',
             'text', None),
        ],
    },
    {
        'title': 'Smoothies',
        'stem': 'Nia is a rational consumer. The table shows her marginal benefit from each smoothie she buys in a '
                'week.',
        'figure': SMOOTHIE_TABLE,
        'parts': [
            ('a', MB, 680,
             'How is marginal benefit different from marginal utility?',
             'Marginal benefit measures the additional satisfaction from one more unit in dollars; marginal utility '
             'measures it in utils. A contrast is needed that says marginal benefit is measured in dollars (or '
             'money); the other side may be utils, happiness or satisfaction ("marginal benefit uses money and '
             'marginal utility uses happiness" earns). A definition of marginal benefit alone, with no contrast, '
             'does not earn the point.',
             'They both measure extra satisfaction, but marginal benefit puts a dollar value on it instead of utils.',
             '"Marginal benefit is the benefit of one more unit." (no contrast)',
             'text', None),
            ('b', MB, 821,
             'If smoothies cost $4 each, how many will Nia buy in a week? Explain.',
             '3, because she buys a smoothie as long as its marginal benefit is greater than or equal to the price: '
             'the 3rd is worth $4, but the 4th is worth only $2, less than $4. The number and a reason comparing '
             'marginal benefit to the price are both needed.',
             '3. The third smoothie is worth $4 to her, which equals the price, but the fourth is only worth $2.',
             '"3." (no reason), or "1, because only the first is worth more than $4."',
             'text', None),
            ('c', MB, 850,
             'If the price falls to $2, how many smoothies will Nia buy? Explain.',
             "4, because the 4th smoothie's marginal benefit ($2) equals the price, but the 5th is worth only $1. "
             'The number and a reason comparing marginal benefit to the price are both needed. Consistency: if (b) '
             'used the rule "she buys only when marginal benefit is greater than the price" (answering 2), the '
             'answer that follows the same rule here (3, with that reason) earns the point.',
             '4. The fourth is worth $2, the same as the price, but the fifth is only worth $1.',
             '"4." (no reason), or "5."',
             'text', None),
            ('d', MB, 927,
             'Use diminishing marginal benefit to explain why Nia buys more smoothies only when the price falls.',
             'Each additional smoothie brings Nia less marginal benefit than the one before, so she buys another one '
             'only when the price falls to (or below) that lower marginal benefit. Both ideas are needed: marginal '
             'benefit falls with each smoothie, and she buys only when the price is at or below the marginal '
             'benefit. "Each smoothie is worth less to her" with no link to the price does not earn the point.',
             "Each extra smoothie is worth less to her ($7, $5, $4...), so she'll only pay for another one if the "
             "price drops to what it's worth.",
             '"Because demand slopes downward." or "Each smoothie is worth less to her." (no link to price)',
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
