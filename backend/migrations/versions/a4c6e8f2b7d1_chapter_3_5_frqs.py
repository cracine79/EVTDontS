"""Chapter 3.5 FRQs: three FRQs, ten points

Approved as drafted in the "Chapter 3.5 FRQ Review" doc (2026-12-04). One point per part; parts are
tagged with the 3.5 topics so scores count toward topic mastery. FRQ 2 carries a table figure. YED keeps
its sign: a positive answer for an inferior good does not earn the point.

Matched by chapter and topic name (ids differ between local and live databases); every step is a
no-op once applied.

Revision ID: a4c6e8f2b7d1
Revises: e2a8c4f6b1d3
Create Date: 2026-12-04
"""
from alembic import op
import sqlalchemy as sa

revision = 'a4c6e8f2b7d1'
down_revision = 'e2a8c4f6b1d3'
branch_labels = None
depends_on = None

CHAPTER = '3.5 Income Elasticity of Demand'
CALC = 'Calculating YED'
TYPES = 'Normal, Inferior, Luxury and Necessity Goods'

SIGN_NOTE = (' YED is not an absolute value, so the sign must be correct: the same number with the wrong sign '
             'does not earn the point.')
NORMAL_NOTE = (' The reason must come from the YED: its sign, or a statement that this good\'s quantity demanded '
               'rose or fell when income rose (or fell). A general story about what people do with more money '
               '("people with more money can afford more", "richer people switch to name brands") does not earn '
               'the point, and neither does a real-world reason alone (the good is cheap, low quality, useful or '
               'good for you).')
LUXURY_NOTE = (' The reason must compare the YED to 1, or compare the percentage change in quantity demanded to '
               'the percentage change in income. A real-world reason alone (the good is expensive, needed, or '
               'something people can live without) does not earn the point: the label depends only on the YED.')

FRQS = [
    {
        'title': 'Music lessons',
        'stem': 'Priya\'s monthly income rises from $2,000 to $2,400. As a result, the number of music lessons '
                'Priya buys each month rises from 4 to 6.',
        'parts': [
            ('a', CALC, 120,
             'Calculate Priya\'s income elasticity of demand for music lessons. Show your work.',
             '2.5, with %ΔQd ÷ %ΔIncome (50% ÷ 20%) shown. Flipping the ratio (20% ÷ 50% = 0.4) does not earn '
             'the point.' + SIGN_NOTE,
             'Income rose 20% and lessons rose 50%, so YED = 50% ÷ 20% = 2.5',
             '"20% ÷ 50% = 0.4" (flipped the ratio)'),
            ('b', TYPES, 208,
             'Based on your answer to part (a), are music lessons a normal good or an inferior good for Priya? '
             'Explain.',
             'Normal, because YED is positive (or because income and quantity demanded both rose).' + NORMAL_NOTE
             + ' If part (a) gave a negative YED, "inferior, because YED is negative" earns the point.',
             'Normal good. YED is positive: when Priya\'s income went up, she bought more lessons.',
             '"Normal, because music lessons are good for you." (no link to the YED)'),
            ('c', TYPES, 523,
             'Based on your answer to part (a), are music lessons a luxury or a necessity for Priya? Explain.',
             'Luxury, because YED is greater than 1 (or because quantity demanded rose by a larger percentage '
             'than income).' + LUXURY_NOTE + ' If part (a) gave a YED between 0 and 1, "necessity, because YED '
             'is less than 1" earns the point.',
             'Luxury. YED is 2.5, which is greater than 1.',
             '"Luxury, because music lessons are expensive." (no comparison to 1)'),
        ],
    },
    {
        'title': 'Three goods when incomes rise',
        'stem': 'Consumer incomes rise by 20 percent. The table shows the resulting percentage change in the '
                'quantity demanded of three goods.',
        'figure': {'type': 'table', 'columns': ['Good', 'Percentage change in quantity demanded'],
                   'rows': [['Store-brand cereal', '−8%'], ['Bread', '+6%'], ['Theme park tickets', '+40%']]},
        'parts': [
            ('a', CALC, 344,
             'Calculate the income elasticity of demand for store-brand cereal. Show your work.',
             '-0.4, with %ΔQd ÷ %ΔIncome (-8% ÷ 20%) shown.' + SIGN_NOTE,
             'YED = -8% ÷ 20% = -0.4',
             '"8% ÷ 20% = 0.4" (dropped the sign)'),
            ('b', TYPES, 381,
             'Is store-brand cereal a normal good or an inferior good? Explain.',
             'Inferior, because YED is negative (or because income rose and quantity demanded fell).'
             + NORMAL_NOTE + ' If part (a) gave a positive YED, "normal, because YED is positive" earns the '
             'point.',
             'Inferior. Incomes went up but people bought less cereal, so YED is negative.',
             '"Inferior, because store-brand cereal is cheap." (no link to the YED)'),
            ('c', TYPES, 482,
             'Which of the three goods is a necessity? Explain.',
             'Bread, because its YED (6% ÷ 20% = 0.3) is between 0 and 1 (or because its quantity demanded rose, '
             'but by a smaller percentage than income). Having picked bread, saying its YED is less than 1 is '
             'enough; it need not also say the YED is positive. Choosing store-brand cereal or theme park '
             'tickets does not earn the point.' + LUXURY_NOTE,
             'Bread. Its YED is 0.3, which is positive but less than 1.',
             '"Store-brand cereal, because its YED (-0.4) is less than 1." (an inferior good, not a necessity)'),
            ('d', TYPES, 523,
             'Are theme park tickets a luxury or a necessity? Explain.',
             'Luxury, because its YED (40% ÷ 20% = 2.0) is greater than 1 (or because quantity demanded rose by '
             'a larger percentage than income).' + LUXURY_NOTE,
             'Luxury. Quantity demanded rose 40%, twice as much as income, so YED = 2.0, greater than 1.',
             '"Luxury, because people can live without theme parks." (no comparison to 1)'),
        ],
    },
    {
        'title': 'A recession',
        'stem': 'During a recession, consumer incomes fall by 10 percent. The income elasticity of demand for '
                'generic-brand pasta is -0.6, and the income elasticity of demand for cruise vacations is 3.0.',
        'parts': [
            ('a', CALC, 396,
             'Calculate the percentage change in the quantity demanded of generic-brand pasta. Show your work.',
             'An increase of 6%, with -0.6 × -10% (or %ΔQd = YED × %ΔIncome) shown. A decrease, or a number '
             'with no work, does not earn the point.',
             '%ΔQd = -0.6 × -10% = +6%. People buy 6% more generic pasta.',
             '"Pasta sales fall 6%." (wrong sign)'),
            ('b', CALC, 254,
             'Calculate the percentage change in the quantity demanded of cruise vacations. Show your work.',
             'A decrease of 30%, with 3.0 × -10% (or %ΔQd = YED × %ΔIncome) shown. An increase, or a number '
             'with no work, does not earn the point.',
             '%ΔQd = 3.0 × -10% = -30%. Cruise sales fall 30%.',
             '"-10% ÷ 3.0 = -3.3%" (divided instead of multiplied)'),
            ('c', TYPES, 543,
             'Lena says cruise vacations are a necessity for her family because they take one every year. Using '
             'the income elasticity of demand, explain whether cruise vacations are a luxury or a necessity.',
             'Luxury, because YED (3.0) is greater than 1; how often Lena\'s family buys cruises does not change '
             'the label.' + LUXURY_NOTE,
             'A luxury. The label depends on YED, and 3.0 is greater than 1.',
             '"A necessity, because her family needs one every year." (ignores the YED)'),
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
