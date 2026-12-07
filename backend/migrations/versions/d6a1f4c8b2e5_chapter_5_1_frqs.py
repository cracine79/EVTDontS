"""Chapter 5.1 FRQs: two FRQs, ten points

Approved in the "Chapter 5.1 FRQ Review" doc (2026-12-07) with every proposal kept: public good and common access
resource traits described in plain words (2c, 2d), monopoly kept (2e), 1(c) MB > MC direction kept as a link back
to 2.8, type and direction together for one point in 2(a)-(e), and 1(a) stays strict (too much or too little must
be compared to the efficient quantity). After the grading test (2026-12-07): 1(a) "MB does not equal MC" earns;
2(e) "market power" without naming monopoly does not earn; 2(c) "free rider problem" without naming public good does
not earn; 2(f) ignoring the external benefit earns without restating that fewer are bought.
Both FRQs are typed with no graph or figure, staying top-line like the 5.1 quiz. Parts are tagged with the 5.1
topics so scores count toward topic mastery.

Matched by chapter and topic name (ids differ between local and live databases); every step is a
no-op once applied.

Revision ID: d6a1f4c8b2e5
Revises: c5f9e3b7a2d4
Create Date: 2026-12-07
"""
from alembic import op
import sqlalchemy as sa

revision = 'd6a1f4c8b2e5'
down_revision = 'c5f9e3b7a2d4'
branch_labels = None
depends_on = None

CHAPTER = '5.1 Introduction to Market Failure'
MF = 'Market Failure and Allocative Efficiency'
SRC = 'Sources of Market Failure'

ASK = ' Identify the type of market failure, and state whether the free market produces too much or too little.'
BOTH = (' The type and the direction are both needed. "Overallocated" or "overproduced" count as too much; '
        '"underallocated" or "underproduced" count as too little.')

# Parts: (label, topic, rewatch seconds, prompt, rubric, sample that earns, sample that does not, kind, check)
FRQS = [
    {
        'title': 'Market failure and efficiency',
        'stem': 'A competitive market for a good reaches its free-market equilibrium quantity.',
        'parts': [
            ('a', MF, 41,
             'Define market failure.',
             'The free market fails to allocate resources efficiently, meaning the quantity it produces is not '
             'allocatively efficient. "The market produces too much or too little" alone does not earn the point '
             'unless it says compared to the efficient (or socially optimal) quantity. "MB does not equal MC at the '
             'quantity the market produces" also earns.',
             "Market failure is when the free market doesn't allocate resources efficiently, so the quantity "
             "produced isn't allocatively efficient.",
             '"When a business fails and goes out of business." (a firm failing, not the market\'s allocation) or '
             '"When the market produces too much or too little." (no comparison to the efficient quantity)',
             'text', None),
            ('b', MF, 52,
             'State the condition for allocative efficiency in terms of marginal benefit (MB) and marginal cost (MC).',
             'MB = MC for the last unit produced.',
             'MB = MC: the benefit of the last unit equals the cost of producing it.',
             '"MB is greater than MC."',
             'text', None),
            ('c', MF, 71,
             'In another market, at the quantity the free market produces, the marginal benefit of the last unit is '
             'greater than its marginal cost. Is too much or too little of the good produced? Explain.',
             'Too little, because the next units are worth more to society than they cost to make, so producing '
             'more would bring the market closer to MB = MC. The direction alone does not earn the point.',
             'Too little. The last unit is worth more than it costs, so making more units would add surplus until '
             'MB = MC.',
             '"Too much, because MB is greater than MC." (wrong direction) or "Too little." (no reason)',
             'text', None),
            ('d', MF, 430,
             'When market failure occurs, what happens to social surplus compared with the allocatively efficient '
             'quantity?',
             'Social surplus is lower (not maximized), or there is a loss of social surplus (deadweight loss).',
             'Social surplus is smaller than it could be. Some surplus is lost.',
             '"Consumer surplus goes up." (does not address total social surplus)',
             'text', None),
        ],
    },
    {
        'title': 'Five problems in Maple Falls',
        'stem': 'The town of Maple Falls relies on the free market for each situation below.',
        'parts': [
            ('a', SRC, 132,
             'When a student gets a flu shot, the classmates around them are less likely to get sick.' + ASK,
             'Positive externality; too little.' + BOTH,
             'Positive externality. Too few flu shots.',
             '"Positive externality. Too many flu shots." (wrong direction)',
             'text', None),
            ('b', SRC, 213,
             'A resident sets off loud fireworks late at night, and the neighbors lose sleep.' + ASK,
             'Negative externality; too much.' + BOTH,
             'Negative externality, so there will be too many fireworks.',
             '"Negative externality." (no direction)',
             'text', None),
            ('c', SRC, 308,
             'The town needs a flood wall. Once it is built, it protects every home, no one can be kept from its '
             "protection, and protecting one home doesn't reduce the protection for the others." + ASK,
             'Public good; too little.' + BOTH + ' The type must be named as "public good"; naming a problem or trait '
             'instead (such as "free rider problem") does not earn the point.',
             "It's a public good. Private firms can't charge people for it, so too little gets built.",
             '"Common access resource, too little." (wrong type)',
             'text', None),
            ('d', SRC, 266,
             'Anyone can fish in the town lake for free, but the fish run out if everyone keeps catching them.' + ASK,
             'Common access resource (or tragedy of the commons); too much.' + BOTH,
             "Common access resource. People overfish because if they don't catch the fish, someone else will.",
             '"Public good, too little." (wrong type and direction)',
             'text', None),
            ('e', SRC, 386,
             'Maple Falls has only one internet provider, and it charges a high price.' + ASK,
             'Monopoly; too little.' + BOTH + ' "Market power" without naming monopoly does not earn the point.',
             'Monopoly. The high price means people buy less, so too little internet service is provided.',
             '"Monopoly, too much, because the firm makes too much money." (wrong direction)',
             'text', None),
            ('f', SRC, 144,
             'A student gets a flu shot, and the classmates around them become less likely to get sick. Explain why '
             'the free market produces too little or too much of flu shots, as you stated in part (a).',
             'Students decide whether to get a flu shot based on their own (private) benefit and ignore the benefit '
             'to classmates, so they buy fewer than the socially optimal quantity. Saying only that buyers ignore the '
             'external benefit (or that the market does not count the benefit to classmates) earns the point; it does '
             'not need to restate that fewer shots are bought, because part (a) gives the direction. If (a) said '
             '"too much", the point still requires the external-benefit reasoning; there is no consistency credit.',
             'Each student only thinks about not getting sick themselves, not about protecting classmates, so fewer '
             'people get shots than would be best for society.',
             '"Because flu shots are expensive." (no private versus external benefit)',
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
