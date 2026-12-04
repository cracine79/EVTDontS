"""Chapter 3.2 FRQs: three FRQs, eleven points

Approved in the "Chapter 3.2 FRQ Review" doc (2026-12-04). One point per part; parts are tagged with
the 3.2 topics so scores count toward topic mastery. FRQ 1 carries its PED table as a figure.

Matched by chapter and topic name (ids differ between local and live databases); every step is a
no-op once applied.

Revision ID: c5e1a7d3f9b2
Revises: b3d9e5a1c7f4
Create Date: 2026-12-04
"""
from alembic import op
import sqlalchemy as sa

revision = 'c5e1a7d3f9b2'
down_revision = 'b3d9e5a1c7f4'
branch_labels = None
depends_on = None

CHAPTER = '3.2 Determinants of Price Elasticity of Demand'
BUDGET = 'Necessity and Proportion of Budget'
SUBST = 'Substitutes and Time Period'

RESPONSE_NOTE = (' Naming the determinant alone does not earn the point; the answer must say how it changes '
                 'what consumers do when the price changes.')

FRQS = [
    {
        'title': 'Doctor visits, paper clips and cars',
        'stem': 'The table shows estimated price elasticity of demand coefficients for three goods.',
        'figure': {'type': 'table', 'columns': ['Good', 'PED coefficient'],
                   'rows': [['Doctor visits', '0.3'], ['Paper clips', '0.2'], ['Restaurant meals', '2.3']]},
        'parts': [
            ('a', BUDGET, 50,
             'Is demand for restaurant meals elastic or inelastic? Explain.',
             'Elastic, because the PED coefficient of 2.3 is greater than 1, or because the percentage change '
             'in quantity demanded is larger than the percentage change in price. Giving a determinant (such '
             'as "restaurant meals are a luxury") instead of the comparison does not earn the point.',
             'Elastic: 2.3 is greater than 1, so quantity demanded changes by a larger percentage than price.',
             '"Elastic, because restaurant meals are a luxury." (a determinant, not the comparison to 1)'),
            ('b', BUDGET, 124,
             'Explain why demand for doctor visits is more inelastic than demand for restaurant meals.',
             'Doctor visits are a necessity (or restaurant meals are a luxury), so consumers cannot cut back '
             'much on doctor visits when the price rises.' + RESPONSE_NOTE,
             'Doctor visits are a necessity, so people keep going even when the price rises. Restaurant meals '
             'are a luxury, so people can eat at home instead.',
             '"Doctor visits are a necessity." (no consumer response)'),
            ('c', BUDGET, 226,
             'Paper clips are not a necessity, yet demand for them is inelastic. Identify the determinant of '
             'price elasticity of demand that explains this, and explain how it makes demand inelastic.',
             'Proportion of budget (or proportion of income): paper clips take up a small share of consumers\' '
             'budgets, so a price rise barely affects them and quantity demanded changes little. Both the '
             'determinant and the consumer response are needed.',
             'Proportion of budget. Paper clips are so cheap that even a big price increase is a tiny share of '
             'income, so people keep buying about the same amount.',
             '"Paper clips are cheap." (determinant not named, no consumer response)'),
            ('d', BUDGET, 314,
             'An investment banker earns $600,000 a year and a service worker earns $30,000 a year. The price '
             'of a used car rises from $10,000 to $15,000. Whose demand for the car is more likely to be '
             'elastic? Explain.',
             'The service worker, because the car takes up a larger proportion of the service worker\'s income, '
             'so they are more sensitive to the price increase.',
             'The service worker: $15,000 is half of their yearly income but a small part of the banker\'s, so '
             'the worker is more sensitive to the price rise.',
             '"The banker, because the banker buys more cars." (wrong person)'),
        ],
    },
    {
        'title': 'Coffee shops on one street',
        'stem': 'Bean There is one of six coffee shops on the same street. All six sell nearly identical coffee.',
        'parts': [
            ('a', SUBST, 358,
             'Is demand for Bean There\'s coffee more likely to be elastic or inelastic? Explain.',
             'Elastic, because there are many close substitutes (the other shops), so customers can easily '
             'switch to another shop when Bean There raises its price.' + RESPONSE_NOTE +
             ' Using a different determinant (such as coffee not being a necessity) instead of the substitutes '
             'in the setup does not earn the point.',
             'Elastic. The other five shops sell nearly the same coffee, so if Bean There raises its price, '
             'customers will go next door.',
             '"Elastic, because coffee is not a necessity." (ignores the substitutes in the setup)'),
            ('b', SUBST, 358,
             'Bean There raises its price by 10%. Using your answer to part (a), will the quantity of coffee '
             'demanded at Bean There fall by more than 10%, less than 10% or exactly 10%? Explain.',
             'More than 10%, because demand is elastic, so the percentage change in quantity demanded is larger '
             'than the percentage change in price. If part (a) said inelastic, "less than 10% because demand is '
             'inelastic" earns the point.',
             'More than 10%: demand is elastic, so quantity demanded falls by a larger percentage than price '
             'rises.',
             '"More than 10%" with no reason'),
            ('c', SUBST, 435,
             'Four of the other coffee shops close. Will demand for Bean There\'s coffee become more elastic or '
             'less elastic? Explain.',
             'Less elastic (more inelastic), because there are fewer close substitutes (or Bean There is closer '
             'to being the only seller). A fuller answer adds that fewer customers can switch away when Bean '
             'There raises its price, but the reason alone with the correct direction earns the point.',
             'Less elastic. With only one other shop left, customers have fewer places to switch to, so they '
             'respond less to a price increase.',
             '"More elastic, because there are fewer shops." (wrong direction)'),
        ],
    },
    {
        'title': 'Gasoline in the short and long run',
        'stem': 'The price elasticity of demand coefficient for gasoline is 0.2 in the short run and 0.7 in the '
                'long run. The price of gasoline rises by 30% and stays high.',
        'parts': [
            ('a', SUBST, 445,
             'Calculate the percentage change in the quantity of gasoline demanded in the short run. Show your '
             'work.',
             'A decrease of 6%, with PED × %ΔP (0.2 × 30%) shown.',
             '0.2 × 30% = 6%, so quantity demanded falls by 6%.',
             '"30 ÷ 0.2 = 150%" (divided instead of multiplied)'),
            ('b', SUBST, 445,
             'Calculate the percentage change in the quantity of gasoline demanded in the long run. Show your '
             'work.',
             'A decrease of 21%, with PED × %ΔP (0.7 × 30%) shown.',
             '0.7 × 30% = 21%, so quantity demanded falls by 21%.',
             '"Falls by 21%" with no work'),
            ('c', SUBST, 445,
             'Is demand for gasoline elastic or inelastic in the long run? Explain.',
             'Inelastic, because 0.7 is less than 1, or because the percentage change in quantity demanded '
             '(21%) is smaller than the percentage change in price (30%). "More elastic than in the short run" '
             'is not the same as elastic.',
             'Inelastic: 0.7 is less than 1, so quantity demanded falls by a smaller percentage (21%) than '
             'price rises (30%).',
             '"Elastic, because it is more elastic than in the short run." (more elastic is not the same as '
             'elastic)'),
            ('d', SUBST, 469,
             'Explain why demand for gasoline is more elastic in the long run than in the short run.',
             'Over a longer time, consumers have more chances to change their habits (for example take the bus, '
             'ride a bike or carpool), so quantity demanded falls by more. Saying only "people have more time" '
             'without how consumers adjust does not earn the point.',
             'Right after the price rise, drivers still need gas. If the price stays high, they can start '
             'carpooling or taking the bus, so they cut back more.',
             '"In the long run, people have more time." (no change in consumer behavior)'),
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
