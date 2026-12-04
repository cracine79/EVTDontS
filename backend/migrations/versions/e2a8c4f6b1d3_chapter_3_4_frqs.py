"""Chapter 3.4 FRQs: three FRQs, ten points

Approved in the "Chapter 3.4 FRQ Review" doc (2026-12-04), with FRQ 1 (d) dropped. One point per part;
parts are tagged with the 3.4 topics so scores count toward topic mastery. FRQ 2 and FRQ 3 carry table
figures. XED keeps its sign: a positive answer for complements does not earn the point.

Matched by chapter and topic name (ids differ between local and live databases); every step is a
no-op once applied.

Revision ID: e2a8c4f6b1d3
Revises: d7f3b9e1a5c6
Create Date: 2026-12-04
"""
from alembic import op
import sqlalchemy as sa

revision = 'e2a8c4f6b1d3'
down_revision = 'd7f3b9e1a5c6'
branch_labels = None
depends_on = None

CHAPTER = '3.4 Cross Price Elasticity of Demand (XED)'
CALC = 'Calculating XED'
REL = 'Complements, Substitutes and Closeness'

SIGN_NOTE = (' XED is never an absolute value, so the sign must be correct: the same number with the wrong sign '
             'does not earn the point.')
REASON_NOTE = (' The reason must come from the XED: its sign, or the directions the price of one good and the '
               'quantity demanded of the other moved. A real-world reason alone (what the goods are or how they '
               'are used) does not earn the point.')
CLOSE_NOTE = (' Closeness compares absolute values (sizes ignoring the sign), whether the goods are complements '
              'or substitutes. Comparing the signed numbers, or naming the relationship type without comparing '
              'sizes, does not earn the point.')

FRQS = [
    {
        'title': 'Game consoles and video games',
        'stem': 'The price of a video game console rises from $400 to $500. As a result, a store\'s weekly sales '
                'of video games fall from 600 games to 480 games.',
        'parts': [
            ('a', CALC, 124,
             'Calculate the cross-price elasticity of demand between video game consoles and video games. Show '
             'your work.',
             '-0.8, with %ΔQd of games ÷ %ΔP of consoles (-20% ÷ 25%) shown. Flipping the ratio (25% ÷ -20% = '
             '-1.25) does not earn the point.' + SIGN_NOTE,
             'Price of consoles rose 25%, game sales fell 20%, so XED = -20% ÷ 25% = -0.8',
             '"20% ÷ 25% = 0.8" (dropped the sign)'),
            ('b', REL, 239,
             'Based on your answer to part (a), are video game consoles and video games complements or '
             'substitutes? Explain.',
             'Complements, because XED is negative (or because the price of consoles and the quantity demanded '
             'of games moved in opposite directions).' + REASON_NOTE + ' If part (a) gave a positive XED, '
             '"substitutes, because XED is positive" earns the point.',
             'Complements. XED is negative: when consoles got more expensive, people bought fewer games.',
             '"Complements, because you need a console to play games." (no link to the XED)'),
            ('c', CALC, 149,
             'Suppose instead that the price of consoles falls by 10%. Using your answer to part (a), calculate '
             'the percentage change in the quantity demanded of video games. Show your work.',
             'An increase of 8%, with -0.8 × -10% (or %ΔQd = XED × %ΔP) shown. A decrease, or a number with no '
             'work, does not earn the point. If part (a) gave a different XED, XED × -10% using that value earns '
             'the point.',
             '-0.8 = %ΔQd ÷ -10%, so %ΔQd = -0.8 × -10% = +8%. Game sales rise 8%.',
             '"Video game sales fall 8%." (wrong sign)'),
        ],
    },
    {
        'title': 'Two brands of orange juice',
        'stem': 'The table shows the price of a carton of Sunny Brand orange juice and the number of cartons of '
                'Valley Brand orange juice a grocery store sells per week, in two different months.',
        'figure': {'type': 'table',
                   'columns': ['Month', 'Price of Sunny Brand', 'Valley Brand cartons sold per week'],
                   'rows': [['March', '$4.00', '200'], ['April', '$5.00', '260']]},
        'parts': [
            ('a', CALC, 314,
             'Calculate the cross-price elasticity of demand between Sunny Brand and Valley Brand orange juice. '
             'Show your work.',
             '1.2, with %ΔQd of Valley ÷ %ΔP of Sunny (30% ÷ 25%) shown. Flipping the ratio (25% ÷ 30% = 0.83) '
             'does not earn the point.' + SIGN_NOTE,
             'Sunny\'s price rose 25% and Valley sales rose 30%, so XED = 30% ÷ 25% = 1.2',
             '"25% ÷ 30% = 0.83" (flipped the ratio)'),
            ('b', REL, 425,
             'Based on your answer to part (a), are Sunny Brand and Valley Brand complements or substitutes? '
             'Explain.',
             'Substitutes, because XED is positive (or because Sunny\'s price and Valley\'s quantity demanded '
             'moved in the same direction).' + REASON_NOTE + ' If part (a) gave a negative XED, "complements, '
             'because XED is negative" earns the point.',
             'Substitutes. XED is positive: when Sunny got more expensive, people bought more Valley instead.',
             '"Substitutes, because they are both orange juice." (no link to the XED)'),
            ('c', REL, 377,
             'In May, the price of Sunny Brand falls. Will the quantity demanded of Valley Brand increase or '
             'decrease? Explain.',
             'Decrease, because the goods are substitutes (positive XED): people switch to the now cheaper '
             'Sunny Brand and buy less Valley Brand. Both the direction and a reason are needed. If part (b) '
             'said complements, "increase" with a complements reason earns the point.',
             'Decrease. They are substitutes, so when Sunny gets cheaper some shoppers switch from Valley to '
             'Sunny.',
             '"Increase, because orange juice is cheaper now." (wrong direction)'),
        ],
    },
    {
        'title': 'Tennis rackets',
        'stem': 'The table shows the cross-price elasticity of demand between the price of Ace tennis rackets and '
                'the quantity demanded of three other goods.',
        'figure': {'type': 'table', 'columns': ['Good', 'XED with the price of Ace rackets'],
                   'rows': [['Tennis balls', '-1.5'], ['Sunscreen', '-0.1'], ['Pro tennis rackets', '2.0']]},
        'parts': [
            ('a', REL, 425,
             'Are Ace rackets and Pro rackets complements or substitutes? Explain.',
             'Substitutes, because the XED (2.0) is positive.' + REASON_NOTE,
             'Substitutes, because XED is positive.',
             '"Substitutes, because they are both tennis rackets." (no link to the XED)'),
            ('b', REL, 466,
             'Which good is more closely related to Ace rackets: tennis balls or sunscreen? Explain.',
             'Tennis balls, because the absolute value of their XED (1.5) is larger than sunscreen\'s (0.1).'
             + CLOSE_NOTE,
             'Tennis balls. Ignoring the signs, 1.5 is much bigger than 0.1, so tennis balls are the closer '
             'complement.',
             '"Sunscreen, because -0.1 is bigger than -1.5." (compared signed numbers)'),
            ('c', CALC, 149,
             'The price of Ace rackets rises by 10%. Calculate the percentage change in the quantity demanded of '
             'tennis balls. Show your work.',
             'A decrease of 15%, with -1.5 × 10% (or %ΔQd = XED × %ΔP) shown. An increase, or a number with no '
             'work, does not earn the point.',
             '%ΔQd = -1.5 × 10% = -15%. Tennis ball sales fall 15%.',
             '"-1.5 ÷ 10 = -0.15%" (divided instead of multiplied)'),
            ('d', REL, 466,
             'Are Ace rackets more closely related to tennis balls or to Pro rackets? Explain.',
             'Pro rackets, because the absolute value of their XED (2.0) is larger than tennis balls\' (1.5).'
             + CLOSE_NOTE,
             'Pro rackets. 2.0 is bigger than 1.5 once you ignore the sign, so Ace is more closely related to '
             'Pro rackets.',
             '"Tennis balls, because complements are more closely related than substitutes." (no comparison of '
             'absolute values)'),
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
