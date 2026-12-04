"""Chapter 3.6 FRQs: three FRQs, ten points

Approved in the "Chapter 3.6 FRQ Review" doc (2026-12-04); rubrics for 1(d), 2(c) and 3(c) loosened
after the owner scored the grading test answers. One point per part; parts are
tagged with the 3.6 topics so scores count toward topic mastery. FRQ 2 carries a table figure.

Matched by chapter and topic name (ids differ between local and live databases); every step is a
no-op once applied.

Revision ID: f8b2d6a4c1e9
Revises: a4c6e8f2b7d1
Create Date: 2026-12-04
"""
from alembic import op
import sqlalchemy as sa

revision = 'f8b2d6a4c1e9'
down_revision = 'a4c6e8f2b7d1'
branch_labels = None
depends_on = None

CHAPTER = '3.6 Price Elasticity of Supply'
CALC = 'Calculating and Interpreting PES'
DETS = 'Determinants of PES'

LABEL_NOTE = (' The reason must compare the PES to 1, or compare the percentage change in quantity supplied to '
              'the percentage change in price. "Sensitive" or "not very responsive to price" alone does not earn '
              'the point.')
WORK_NOTE = (' Writing the division with the given numbers (for example 3 / 10 = 0.3) counts as work shown; '
             'percent signs and labels are not required.')
DET_NOTE = (' The answer must link the determinant to this good. A reason from outside the video (the good is '
            'expensive, popular, or a luxury) or a demand-side reason does not earn the point.')

FRQS = [
    {
        'title': 'Car wash',
        'stem': 'A car wash has four wash bays, but two of them sit empty most of the day. When the price of a car '
                'wash rises from $10 to $12, the number of cars the owner is willing to wash each day rises from '
                '50 to 65.',
        'parts': [
            ('a', CALC, 161,
             'Calculate the price elasticity of supply of car washes. Show your work.',
             '1.5, with %ΔQs ÷ %ΔP (30% ÷ 20%) shown. Flipping the ratio (20% ÷ 30% = 0.67) does not earn the '
             'point.' + WORK_NOTE,
             'Price rose 20% and quantity supplied rose 30%, so PES = 30% ÷ 20% = 1.5',
             '"20% ÷ 30% = 0.67" (flipped the ratio)'),
            ('b', CALC, 190,
             'Based on your answer to part (a), is the supply of car washes elastic or inelastic? Explain.',
             'Elastic, because PES is greater than 1 (or because quantity supplied rose by a larger percentage '
             'than price).' + LABEL_NOTE + ' If part (a) gave a PES below 1, "inelastic, because PES is less '
             'than 1" earns the point.',
             'Elastic. PES is 1.5, which is greater than 1.',
             '"Elastic, because the owner is sensitive to price." (no comparison to 1)'),
            ('c', CALC, 218,
             'Assume the price elasticity of supply stays at your answer to part (a). If the price of a car wash '
             'falls by 10 percent, calculate the percentage change in the quantity of car washes supplied. Show '
             'your work.',
             'A decrease of 15%, with 1.5 × -10% (or %ΔQs = PES × %ΔP) shown. An increase, or a number with no '
             'work, does not earn the point. If part (a) gave a different PES, PES × -10% using that value earns '
             'the point.',
             '%ΔQs = 1.5 × -10% = -15%. The owner washes 15% fewer cars.',
             '"-10% ÷ 1.5 = -6.7%" (divided instead of multiplied)'),
            ('d', DETS, 541,
             'Identify the determinant of price elasticity of supply shown by the empty wash bays, and explain how '
             'it affects the price elasticity of supply of car washes.',
             'Either names spare capacity (or unused capital or equipment), or explains that the empty bays let '
             'the owner raise output quickly when price rises, making supply more elastic. The bare name '
             '"spare capacity" with no explanation earns the point, and so does the explanation without the '
             'name.' + DET_NOTE,
             'Spare capacity. The empty bays mean the owner can wash more cars right away when the price goes '
             'up, so supply is more elastic.',
             '"The empty bays make supply more elastic." (does not name spare capacity or say why)'),
        ],
    },
    {
        'title': 'Frozen pizza and handmade violins',
        'stem': 'The price of frozen pizza and the price of handmade violins each rise by 10 percent. The table '
                'shows the resulting percentage change in the quantity supplied of each good. Frozen pizza is '
                'made in factories by workers who can be trained in a day. Handmade violins are made by '
                'craftsmen who train for years and use specialized tools.',
        'figure': {'type': 'table', 'columns': ['Good', 'Percentage change in quantity supplied'],
                   'rows': [['Frozen pizza', '+18%'], ['Handmade violins', '+3%']]},
        'parts': [
            ('a', CALC, 321,
             'Calculate the price elasticity of supply of handmade violins. Show your work.',
             '0.3, with %ΔQs ÷ %ΔP (3% ÷ 10%) shown. Flipping the ratio (10% ÷ 3% = 3.3) does not earn the '
             'point.' + WORK_NOTE,
             'PES = 3% ÷ 10% = 0.3',
             '"10% ÷ 3% = 3.3" (flipped the ratio)'),
            ('b', CALC, 363,
             'Based on your answer to part (a), is the supply of handmade violins elastic or inelastic? Explain.',
             'Inelastic, because PES is less than 1 (or because quantity supplied rose by a smaller percentage '
             'than price).' + LABEL_NOTE + ' If part (a) gave a PES above 1, "elastic, because PES is greater '
             'than 1" earns the point.',
             'Inelastic. Quantity supplied rose only 3% when price rose 10%, so PES is 0.3, less than 1.',
             '"Inelastic, because violin makers don\'t respond much to price." (no comparison to 1)'),
            ('c', DETS, 477,
             'Using the mobility of factors of production, explain why the supply of handmade violins is more '
             'inelastic than the supply of frozen pizza.',
             'Explains that violin production cannot be expanded quickly because of how violins are made: '
             'skilled craftsmen and specialized tools cannot be added quickly when price rises (low mobility of '
             'factors). "Violins are handmade, so it is hard to make more quickly" earns the point. An explanation '
             'about violins alone earns; it need not also describe pizza.' + DET_NOTE,
             'Violin makers need years of training and special tools, so when the price rises it is hard to bring '
             'in more workers or equipment. Factors are not mobile, so supply is inelastic.',
             '"Violins are expensive and fewer people buy them." (a demand reason, not mobility of factors)'),
        ],
    },
    {
        'title': 'Cherries in the short and long run',
        'stem': 'The price of cherries rises by 25 percent and stays at the new, higher level. One month after the '
                'price rise, the quantity of cherries supplied is 5 percent higher. Five years after the price '
                'rise, the quantity of cherries supplied is 30 percent higher than before the price rise.',
        'parts': [
            ('a', CALC, 161,
             'Calculate the price elasticity of supply of cherries one month after the price rise. Show your '
             'work.',
             '0.2, with %ΔQs ÷ %ΔP (5% ÷ 25%) shown. Flipping the ratio (25% ÷ 5% = 5) does not earn the point.' + WORK_NOTE,
             'PES = 5% ÷ 25% = 0.2',
             '"25% ÷ 5% = 5" (flipped the ratio)'),
            ('b', CALC, 161,
             'Calculate the price elasticity of supply of cherries five years after the price rise. Show your '
             'work.',
             '1.2, with %ΔQs ÷ %ΔP (30% ÷ 25%) shown. The 30% is measured from before the price rise, so '
             'subtracting the first month\'s 5% does not earn the point.' + WORK_NOTE,
             'PES = 30% ÷ 25% = 1.2',
             '"(30% − 5%) ÷ 25% = 1.0" (used only the extra change after the first month)'),
            ('c', DETS, 630,
             'Explain why the supply of cherries is more elastic after five years than after one month.',
             'Over a longer time, producers have more time to adjust: they can bring more factors of production '
             'into the industry (plant more trees, hire workers, add land) or see that the price stays high, so '
             'quantity supplied responds more. "Producers have more time to adjust" earns the point. Only '
             'restating the question ("five years is longer than one month") does not.',
             'In one month growers can only pick what is already on the trees. In five years they can plant more '
             'cherry trees and hire more workers, so quantity supplied rises much more.',
             '"Because five years is longer than one month." (restates the question; no reason producers can '
             'respond more)'),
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
