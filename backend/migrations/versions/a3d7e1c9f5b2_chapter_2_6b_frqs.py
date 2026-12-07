"""Chapter 2.6b FRQs: two FRQs, eight points

Approved in the "Chapter 2.6b FRQ Review" doc (2026-12-06): 1(c) keeps the batch outside the table; 1(d) stays
strict ("the helpers are less efficient" alone does not earn); 2(b) kept; 2(d) accepts "marginal cost is the price
he needs for each one" without the quantity-at-each-price reading.
Both FRQs are typed and built on a table figure: FRQ 1 (candles) is a total cost table, FRQ 2 (car washes) a
marginal cost table. Parts are tagged with the 2.6b topics so scores count toward topic mastery.

Matched by chapter and topic name (ids differ between local and live databases); every step is a
no-op once applied.

Revision ID: a3d7e1c9f5b2
Revises: f1a5c3e7b9d2
Create Date: 2026-12-06
"""
from alembic import op
import sqlalchemy as sa

revision = 'a3d7e1c9f5b2'
down_revision = 'f1a5c3e7b9d2'
branch_labels = None
depends_on = None

CHAPTER = '2.6b Marginal Cost and Supply'
CALC = 'Calculating Marginal Cost'
OUTPUT = 'Marginal Cost and Output Decisions'

WORK_NOTE = (' Writing the calculation with the numbers (for example 24 − 19 = 5) counts as work shown; '
             'labels are not required. A correct number with no work does not earn the point.')

# Marginal cost: $3, $4, $5, $7, $9.
CANDLE_TABLE = {
    'type': 'table',
    'caption': "Sam's daily total cost of making candles",
    'columns': ['Candles', 'Total cost'],
    'rows': [['0', '$12'], ['1', '$15'], ['2', '$19'], ['3', '$24'], ['4', '$31'], ['5', '$40']],
}

CAR_WASH_TABLE = {
    'type': 'table',
    'caption': "Omar's marginal cost of each car wash in a day",
    'columns': ['Car wash', 'Marginal cost'],
    'rows': [['1st', '$6'], ['2nd', '$8'], ['3rd', '$10'], ['4th', '$13'], ['5th', '$17']],
}

# Parts: (label, topic, rewatch seconds, prompt, rubric, sample that earns, sample that does not, kind, check)
FRQS = [
    {
        'title': 'Candles',
        'stem': "Sam makes and sells candles from a workspace he rents for $12 a day. The table shows Sam's total "
                'cost of making different quantities of candles in a day.',
        'figure': CANDLE_TABLE,
        'parts': [
            ('a', CALC, 215,
             'Calculate the marginal cost of the 3rd candle. Show your work.',
             '$5, with work ($24 − $19). The number and the work are both needed. A bare "$5" (or "5") does not earn '
             'the point: the two total costs being subtracted must appear in the answer.' + WORK_NOTE,
             '24 − 19 = $5',
             '"$5" (no work), or "$24" (total cost, not marginal cost).',
             'text', None),
            ('b', CALC, 243,
             'Is the $12 rent part of the marginal cost of the 1st candle? Explain.',
             'No, because Sam pays the rent whether he makes zero candles or more; marginal cost counts only the '
             'additional cost of making one more candle. "No" and that reason are both needed.',
             "No. He pays the $12 even if he makes nothing, so it isn't an extra cost of making a candle. The 1st "
             'candle only adds $3.',
             '"Yes, it\'s part of his costs." or "No." (no reason)',
             'text', None),
            ('c', CALC, 373,
             'For a holiday order, Sam raises output from 20 to 30 candles a day, and his total cost rises from '
             '$150 to $200. Calculate the marginal cost of each of the 21st through 30th candles. Show your work.',
             '$5 per candle, with work (($200 − $150) ÷ (30 − 20) = $50 ÷ 10). The number and the work are both '
             'needed. The change in total cost alone ($50) does not earn the point.' + WORK_NOTE.replace(
                 '24 − 19 = 5', '50 ÷ 10 = 5'),
             '$50 ÷ 10 = $5 per candle',
             '"$50" (change in total cost only), or "$5" (no work).',
             'text', None),
            ('d', CALC, 133,
             "Sam can't rent a bigger workspace quickly, so to make more candles he hires helpers who share his one "
             "workspace. Explain why this makes Sam's marginal cost rise as he makes more candles.",
             'Each added helper produces fewer candles than the one before (they crowd the same workspace), so each '
             'additional candle costs more to make. The reason must link less output per added worker to a higher '
             'cost per added candle. "The helpers are less efficient" (or "less productive") on its own, with no '
             'link to the cost of each extra candle, does not earn the point.',
             "The helpers get in each other's way, so each one makes fewer candles. Sam pays the same wage for less "
             'output, so each extra candle costs more.',
             '"Because he has to pay more workers." (no link to output per worker), or "Because the helpers are less '
             'efficient." (no link to cost)',
             'text', None),
        ],
    },
    {
        'title': 'Car washes',
        'stem': 'Omar runs a car wash. Many car washes in town charge the same price, so Omar takes the market price '
                "as given. The table shows Omar's marginal cost of each car wash in a day.",
        'figure': CAR_WASH_TABLE,
        'parts': [
            ('a', OUTPUT, 473,
             'If the price of a car wash is $10, how many car washes will Omar do in a day? Explain.',
             '3, because he does a car wash as long as the price is greater than or equal to its marginal cost: the '
             '3rd costs $10 more, but the 4th costs $13, more than $10. The number and a reason comparing the price '
             'to marginal cost are both needed.',
             '3. The third wash costs him $10 extra, which the $10 price covers, but the fourth costs $13.',
             '"3." (no reason), or "1, because only the first costs less than $10."',
             'text', None),
            ('b', OUTPUT, 483,
             'If the price is $5, how many car washes will Omar do? Explain.',
             '0, because even the 1st car wash adds $6 to his cost, more than the $5 he would get for it. The number '
             'and the reason are both needed.',
             "None. The first wash costs him $6 more, and he'd only get $5, so he'd lose money.",
             '"0." (no reason), or "1, because he has to do at least one."',
             'text', None),
            ('c', OUTPUT, 522,
             'If the price rises to $13, how many car washes will Omar do? Explain.',
             "4, because the 4th car wash's marginal cost ($13) equals the price, but the 5th costs $17. The number "
             'and a reason comparing the price to marginal cost are both needed. Consistency: if (a) used the rule '
             '"he works only when the price is greater than marginal cost" (answering 2), the answer that follows '
             'the same rule here (3, with that reason) earns the point.',
             "4. Now the $13 price covers the fourth wash's $13 marginal cost, but not the fifth's $17.",
             '"4." (no reason), or "5, because the price went up."',
             'text', None),
            ('d', OUTPUT, 659,
             "Explain why Omar's marginal cost curve is also his supply curve.",
             'The marginal cost of each car wash is the lowest price Omar must get to be willing to do it, so at '
             'each price the marginal cost curve shows how many car washes he will supply. The link between marginal '
             'cost and the price Omar needs is required: "marginal cost shows the price he needs to do each one" '
             'earns the point even without saying how many he supplies at each price. "Both slope upward" or '
             '"marginal cost rises" with no link to price does not earn the point.',
             "Each wash's marginal cost is the minimum price he needs to do it. So reading the MC curve at any price "
             "tells you how many washes he'll supply.",
             '"Because both slope upward." or "Because marginal cost goes up." (no link to price)',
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
