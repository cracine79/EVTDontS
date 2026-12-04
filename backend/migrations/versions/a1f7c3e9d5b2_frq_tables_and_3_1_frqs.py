"""FRQ practice: frq, frq_part and frq_part_attempt tables, plus the three 3.1 FRQs

Approved in the "Chapter 3.1 FRQ Review" doc (2026-12-04). One point per part; parts are tagged with
the 3.1 topics so self-scores count toward topic mastery.

Matched by chapter and topic name (ids differ between local and live databases); every step is a
no-op once applied.

Revision ID: a1f7c3e9d5b2
Revises: f4c8a2e6b1d9
Create Date: 2026-12-04
"""
from alembic import op
import sqlalchemy as sa

revision = 'a1f7c3e9d5b2'
down_revision = 'f4c8a2e6b1d9'
branch_labels = None
depends_on = None

CHAPTER = '3.1 Price Elasticity of Demand (PED)'
CALC = 'Calculating PED'
ELASTIC = 'Elastic, Inelastic and Unit Elastic Demand'
PERFECT = 'Perfectly Elastic and Perfectly Inelastic Demand'

ABS_NOTE = ' A negative answer also earns the point (PED is usually given as an absolute value).'

FRQS = [
    {
        'title': 'Movie tickets',
        'stem': 'When a movie theater raises the price of a ticket from $8 to $10, the number of tickets '
                'sold each night falls from 500 to 450.',
        'parts': [
            ('a', CALC, 235,
             'Calculate the percentage change in the price of a ticket. Show your work.',
             'A 25% increase, with (new price − original price) ÷ original price shown.',
             '(10 − 8) ÷ 8 × 100 = 25% increase',
             '"$2 increase" (the dollar change, not the percentage change)'),
            ('b', CALC, 235,
             'Calculate the price elasticity of demand coefficient for movie tickets over this price range. '
             'Show your work.',
             'PED = 0.4, with %ΔQd ÷ %ΔP shown.' + ABS_NOTE,
             '%ΔQd = (450 − 500) ÷ 500 × 100 = −10%. PED = |−10% ÷ 25%| = 0.4',
             '"25 ÷ 10 = 2.5" (the fraction is upside down)'),
            ('c', ELASTIC, 412,
             'Using your answer to part (b), is demand for movie tickets elastic, inelastic or unit elastic? '
             'Explain.',
             'Inelastic, because PED is less than 1, or because the percentage change in quantity demanded is '
             'smaller than the percentage change in price. Saying only "relatively insensitive" does not earn '
             'the point. If part (b) was wrong, the point is earned for a correct conclusion from that number.',
             'Inelastic: 0.4 is less than 1, so quantity demanded fell by a smaller percentage (10%) than '
             'price rose (25%).',
             '"Inelastic, because people still go to the movies." (no comparison to 1 or of the percentages)'),
            ('d', CALC, 412,
             'Assume the price elasticity of demand coefficient stays the same. If the theater instead '
             'lowered the price of a ticket by 10%, by what percentage would the quantity of tickets demanded '
             'change? Show your work.',
             'An increase of 4%, with PED × %ΔP shown (or the correct result from your part (b) '
             'number).',
             '0.4 × 10% = 4%, so quantity demanded rises by 4%.',
             '"Falls by 4%" (wrong direction: a lower price raises quantity demanded)'),
        ],
    },
    {
        'title': 'Concert T-shirts',
        'stem': 'At a concert, the price of a band T-shirt rises from $20 to $25, and the number of T-shirts '
                'sold falls from 200 to 120.',
        'parts': [
            ('a', CALC, 502,
             'Calculate the price elasticity of demand coefficient for T-shirts over this price range. '
             'Show your work.',
             'PED = 1.6, with both percentage changes and the division shown.' + ABS_NOTE,
             '%ΔP = (25 − 20) ÷ 20 × 100 = 25%. %ΔQd = (120 − 200) ÷ 200 '
             '× 100 = −40%. PED = |−40% ÷ 25%| = 1.6',
             '"80 ÷ 5 = 16" (unit and dollar changes, not percentage changes)'),
            ('b', ELASTIC, 588,
             'Using your answer to part (a), is demand for T-shirts elastic, inelastic or unit elastic? '
             'Explain.',
             'Elastic, because PED is greater than 1, or because the percentage change in quantity demanded '
             'is larger than the percentage change in price. Saying only "relatively sensitive" does not earn '
             'the point. If part (a) was wrong, the point is earned for a correct conclusion from that number.',
             'Elastic: 1.6 is greater than 1, so quantity demanded fell by a larger percentage (40%) than '
             'price rose (25%).',
             '"Elastic, because quantity demanded changed a lot." (no comparison)'),
            ('c', ELASTIC, 588,
             'At the next concert, the band lowers the price of a T-shirt by 10%. Will the quantity of '
             'T-shirts demanded increase by more than 10%, less than 10% or exactly 10%? Explain.',
             'More than 10%, with elastic demand (or PED greater than 1) as the reason. Naming elastic demand '
             'is enough; a fuller answer adds that the percentage change in quantity demanded is larger than '
             'the percentage change in price.',
             'More than 10%: demand is elastic, so a price cut leads to a larger percentage increase in '
             'quantity demanded.',
             '"More than 10%" with no reason'),
            ('d', CALC, 502,
             'Assume the price elasticity of demand coefficient from part (a) stays the same. By what '
             'percentage must the band lower the price of a T-shirt for the quantity demanded to increase by '
             '32%? Show your work.',
             'A 20% price decrease, with %ΔQd ÷ PED shown (or the correct result from your part (a) '
             'number).',
             '32% ÷ 1.6 = 20% price decrease',
             '"32 × 1.6 = 51.2%" (multiplied instead of divided)'),
        ],
    },
    {
        'title': 'Special cases',
        'stem': 'A pharmacy raises the price of a life-saving medicine from $50 to $60 per dose, and the '
                'quantity demanded stays at 1,000 doses per month.',
        'parts': [
            ('a', PERFECT, 684,
             'Calculate the price elasticity of demand coefficient for the medicine. Show your work.',
             'PED = 0, with 0% ÷ 20% shown.',
             '%ΔP = (60 − 50) ÷ 50 × 100 = 20%. %ΔQd = 0%. PED = 0% ÷ 20% = 0',
             '"0" with no work'),
            ('b', PERFECT, 684,
             'Identify the type of demand for the medicine.',
             'Perfectly inelastic (or the correct type for your part (a) number).',
             'Perfectly inelastic',
             '"Inelastic" (missing "perfectly")'),
            ('c', PERFECT, 728,
             'A firm can sell any quantity of its product at $5 per unit but would sell none at any price '
             'above $5. Identify the price elasticity of demand coefficient for the firm\'s product.',
             'Infinity (infinite), or naming it perfectly elastic.',
             'PED is infinite (perfectly elastic demand).',
             '"0" (mixes up perfectly elastic and perfectly inelastic)'),
            ('d', ELASTIC, 642,
             'When the price of a bus ticket rises by 12%, the quantity of bus tickets demanded falls by 12%. '
             'Identify the type of demand for bus tickets.',
             'Unit elastic (or unitary elastic).',
             'Unit elastic: PED = 12% ÷ 12% = 1',
             '"Perfectly elastic"'),
        ],
    },
]


def upgrade():
    conn = op.get_bind()
    insp = sa.inspect(conn)
    if not insp.has_table('frq'):
        op.create_table(
            'frq',
            sa.Column('id', sa.Integer(), primary_key=True),
            sa.Column('chapter_id', sa.Integer(), sa.ForeignKey('chapter.id', name='frq_chapter_id'), nullable=False),
            sa.Column('order', sa.Integer(), nullable=False),
            sa.Column('title', sa.String(length=100), nullable=False),
            sa.Column('stem', sa.Text(), nullable=False),
            sa.Column('figure', sa.JSON(), nullable=True),
        )
    if not insp.has_table('frq_part'):
        op.create_table(
            'frq_part',
            sa.Column('id', sa.Integer(), primary_key=True),
            sa.Column('frq_id', sa.Integer(), sa.ForeignKey('frq.id', name='frq_part_frq_id'), nullable=False),
            sa.Column('topic_id', sa.Integer(), sa.ForeignKey('question_topic.id', name='frq_part_topic_id'), nullable=False),
            sa.Column('order', sa.Integer(), nullable=False),
            sa.Column('label', sa.String(length=10), nullable=False),
            sa.Column('prompt', sa.Text(), nullable=False),
            sa.Column('rubric', sa.Text(), nullable=False),
            sa.Column('sample_full', sa.Text(), nullable=False),
            sa.Column('sample_miss', sa.Text(), nullable=True),
            sa.Column('video_start', sa.Integer(), nullable=True),
        )
    if not insp.has_table('frq_part_attempt'):
        op.create_table(
            'frq_part_attempt',
            sa.Column('id', sa.Integer(), primary_key=True),
            sa.Column('user_id', sa.Integer(), sa.ForeignKey('user.id', name='frq_attempt_user_id'), nullable=False),
            sa.Column('part_id', sa.Integer(), sa.ForeignKey('frq_part.id', name='frq_attempt_part_id'), nullable=False),
            sa.Column('answer_text', sa.Text(), nullable=False),
            sa.Column('earned', sa.Boolean(), nullable=False),
            sa.Column('scored_by', sa.String(length=10), nullable=False),
            sa.Column('feedback', sa.Text(), nullable=True),
            sa.Column('answered_at', sa.DateTime(), nullable=False),
        )
        op.create_index('ix_frq_part_attempt_user_id', 'frq_part_attempt', ['user_id'])

    chapter_id = conn.execute(sa.text("SELECT id FROM chapter WHERE name = :n"), {'n': CHAPTER}).scalar()
    if chapter_id is None:
        return
    topics = dict(conn.execute(sa.text("SELECT name, id FROM question_topic WHERE chapter_id = :c"),
                               {'c': chapter_id}).fetchall())

    for order, frq in enumerate(FRQS, start=1):
        exists = conn.execute(sa.text("SELECT id FROM frq WHERE chapter_id = :c AND title = :t"),
                              {'c': chapter_id, 't': frq['title']}).scalar()
        if exists:
            continue
        frq_id = conn.execute(sa.text(
            'INSERT INTO frq (chapter_id, "order", title, stem) VALUES (:c, :o, :t, :s) RETURNING id'),
            {'c': chapter_id, 'o': order, 't': frq['title'], 's': frq['stem']}).scalar()
        for p_order, (label, topic, start, prompt, rubric, full, miss) in enumerate(frq['parts'], start=1):
            conn.execute(sa.text(
                'INSERT INTO frq_part (frq_id, topic_id, "order", label, prompt, rubric, sample_full, '
                'sample_miss, video_start) VALUES (:f, :t, :o, :l, :p, :r, :sf, :sm, :v)'),
                {'f': frq_id, 't': topics[topic], 'o': p_order, 'l': label, 'p': prompt, 'r': rubric,
                 'sf': full, 'sm': miss, 'v': start})


def downgrade():
    pass
