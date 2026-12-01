"""Chapter 5.1: twenty new questions, two subtopics, three questions saved for later, one moved to 5.2

Reviewed and approved in the "Chapter 5.1 Question Review" doc (2026-11-30):
  * "Market Failure Introduced" -> "Market Failure and Allocative Efficiency" (keeps the definition question);
    the NOT-a-source, positive/negative externality and monopoly questions move to "Sources of Market Failure".
  * Saved: the public goods traits, free rider and overfished oceans questions leave the database (with their
    answers and any progress). Their text and answers are kept in SAVED below and in
    seed_files/saved_questions/unit5.json for the public goods and common access resources chapters.
  * Moved: the MSB = MSC question goes to 5.2 (topic "Negative Externalities of Consumption"), rewatch 9:46.
  * New: eleven on market failure and allocative efficiency, nine on sources of market failure.

Matched by chapter name, topic name and question text (ids differ between local and live databases);
each step is a no-op once applied.

Revision ID: f3a9d5b7c1e4
Revises: e2f8c4a6d1b9
Create Date: 2026-11-30
"""
from alembic import op
import sqlalchemy as sa

revision = 'f3a9d5b7c1e4'
down_revision = 'e2f8c4a6d1b9'
branch_labels = None
depends_on = None

CHAPTER = '5.1 Introduction to Market Failure'
OLD_TOPIC = 'Market Failure Introduced'
TOPICS = {
    'mf': 'Market Failure and Allocative Efficiency',
    'src': 'Sources of Market Failure',
}

MOVING = [
    'Which of the following is NOT a source of market failure?',
    'Which of the following is the best example of a positive externality?',
    'Which of the following is the best example of a negative externality?',
    'Why is monopoly considered a source of market failure?',
]

# Taken out of 5.1, kept here to re-add later: (text, video_start in the 5.1 video, [(answer, is_correct)]) A-E order
SAVED = [
    ('Public goods have which two characteristics?', 299,
     [('Rivalrous and excludable', False), ('Rivalrous and non-excludable', False),
      ('Non-rivalrous and excludable', False), ('Non-rivalrous and non-excludable', True),
      ('Scarce and expensive', False)]),
    ('The free rider problem is most closely associated with which type of market failure?', 315,
     [('Monopoly', False), ('Public goods', True), ('Negative externalities of production', False),
      ('Price floors', False), ('Demerit goods', False)]),
    ('Ocean fish stocks are often overfished because they are', 247,
     [('rivalrous and non-excludable common access resources', True), ('non-rivalrous public goods', False),
      ('produced by a monopoly', False), ('subject to a binding price ceiling', False),
      ('goods with a positive externality of consumption', False)]),
]

TO_5_2 = {
    'text': "Resources are allocated efficiently from society's point of view where",
    'chapter': '5.2 Negative Externalities of Consumption',
    'topic': 'Negative Externalities of Consumption',
    'video_start': 586,
}

# (topic, text, video_start seconds, [(answer, is_correct), ...]) in A-E order
NEW_QUESTIONS = [
    ('mf', 'Allocative efficiency is achieved at the quantity where', 47,
     [('total revenue is maximized', False), ('marginal benefit equals marginal cost', True),
      ('marginal benefit is greater than marginal cost', False), ('price equals zero', False),
      ('quantity demanded is greatest', False)]),
    ('mf', 'When a market failure occurs, which of the following is true at the quantity produced by the free '
           'market?', 69,
     [('Marginal benefit equals marginal cost.', False), ('Total social surplus is maximized.', False),
      ('Resources are allocated efficiently.', False), ('Marginal benefit does not equal marginal cost.', True),
      ('The government has set a price below equilibrium.', False)]),
    ('mf', 'Which of the following is true when a market fails?<br><br>'
           'I. Resources are not allocated efficiently.<br>'
           'II. Too much or too little of the good may be produced.<br>'
           'III. Total social surplus is maximized.', 417,
     [('I only', False), ('II only', False), ('III only', False), ('I and II only', True), ('I, II and III', False)]),
    ('mf', 'When a market failure occurs, total social surplus is', 423,
     [('less than it would be at the allocatively efficient quantity', True),
      ('greater than it would be at the allocatively efficient quantity', False),
      ('equal to what it would be at the allocatively efficient quantity', False),
      ('equal to zero', False), ('equal to consumer surplus only', False)]),
    ('mf', 'Which of the following is an example of market failure?', 38,
     [('A restaurant closes because too few customers visit it.', False),
      ('The price of gasoline rises after a decrease in supply.', False),
      ('The free market produces more of a good than the allocatively efficient quantity.', True),
      ('A consumer cannot afford to buy a new car.', False),
      ('A firm lowers its price to attract more customers.', False)]),
    ('mf', 'If a market fails, the quantity produced by the free market will be', 69,
     [('equal to the allocatively efficient quantity', False),
      ('always greater than the allocatively efficient quantity', False),
      ('always less than the allocatively efficient quantity', False), ('zero', False),
      ('either greater than or less than the allocatively efficient quantity', True)]),
    ('mf', 'A student goes to school so that she can go to college and get a better job someday. The benefit she '
           'receives is called', 94,
     [('private benefit', True), ('external benefit', False), ('marginal cost', False), ('social cost', False),
      ('producer surplus', False)]),
    ('mf', 'One reason the free market can fail to allocate resources efficiently is that individuals make decisions '
           'according to', 144,
     [('the benefit to society rather than their private benefit', False),
      ('their private benefit rather than the benefit to society', True),
      ('the price set by the government', False), ('the marginal cost to society only', False),
      ('what other buyers choose to purchase', False)]),
    ('mf', 'Which of the following statements about market failure is true?', 69,
     [('Market failure occurs only when too much of a good is produced.', False),
      ('Market failure occurs only when a firm loses money.', False),
      ('At the free market quantity, marginal benefit equals marginal cost.', False),
      ('The quantity the free market produces is not allocatively efficient.', True),
      ('Market failure maximizes total social surplus.', False)]),
    ('mf', 'In the market for a good, at the quantity produced by the free market, the marginal benefit of the last '
           'unit is $8 and the marginal cost of the last unit is $5. Which of the following is true?', 47,
     [('The market is allocatively efficient.', False), ('Total social surplus is maximized.', False),
      ('Marginal benefit equals marginal cost.', False), ('There is no market failure.', False),
      ('The market is not allocatively efficient.', True)]),
    ('mf', 'In the market for a good, at the quantity produced by the free market, the marginal benefit of the last '
           'unit is $6 and the marginal cost of the last unit is $6. Which of the following is true?', 47,
     [('There is a market failure.', False), ('Resources are allocated efficiently.', True),
      ('Too much of the good is produced.', False), ('Too little of the good is produced.', False),
      ('There is a loss of social surplus.', False)]),

    ('src', 'Which of the following can be a source of market failure?<br><br>'
            'I. Negative externalities<br>'
            'II. Public goods<br>'
            'III. Monopoly', 412,
     [('I only', False), ('III only', False), ('I and II only', False), ('II and III only', False),
      ('I, II and III', True)]),
    ('src', 'A positive externality occurs when', 434,
     [('a buyer receives a benefit from consuming a good', False),
      ('a seller earns a profit from selling a good', False),
      ('someone who is not the buyer or the seller benefits from a transaction', True),
      ('the government provides a good for free', False), ('the price of a good falls', False)]),
    ('src', 'A negative externality occurs when', 450,
     [('someone external to a transaction is harmed by the transaction', True),
      ('a buyer pays a higher price for a good', False), ('a seller earns less revenue than expected', False),
      ('a good runs out because everyone uses it', False), ('only one firm sells a good', False)]),
    ('src', 'A town has only one liquor store instead of many stores competing with one another. Compared with a '
            'competitive market, the one store will most likely', 371,
     [('charge a lower price and sell more', False), ('charge a lower price and sell less', False),
      ('charge a higher price and sell more', False), ('charge a higher price and sell less', True),
      ('charge the same price and sell the same quantity', False)]),
    ('src', 'In a free market with a negative externality, the quantity of the good produced will most likely be', 456,
     [('less than the allocatively efficient quantity', False),
      ('greater than the allocatively efficient quantity', True),
      ('equal to the allocatively efficient quantity', False), ('zero', False),
      ('determined by the government', False)]),
    ('src', 'Which of the following sources of market failure typically result in too little of a good being '
            'produced?<br><br>'
            'I. Positive externalities<br>'
            'II. Public goods<br>'
            'III. Monopoly', 434,
     [('I only', False), ('II only', False), ('I and III only', False), ('II and III only', False),
      ('I, II and III', True)]),
    ('src', 'Which of the following sources of market failure typically results in too much of a good being '
            'consumed?', 478,
     [('Positive externalities', False), ('Public goods', False), ('Monopoly', False),
      ('Common access resources', True), ('Perfect competition', False)]),
    ('src', 'A group of teenagers throws a loud party. The neighbors, who are not at the party, lose sleep because of '
            'the loud music. This is an example of', 202,
     [('a positive externality', False), ('a public good', False), ('a negative externality', True),
      ('a common access resource', False), ('a monopoly', False)]),
    ('src', 'Students who attend school help create a more educated workforce and lower crime rates, which benefit '
            'people other than the students. If students decide how much schooling to get based only on their '
            'private benefit, the free market will most likely provide', 150,
     [('too little education, because of a positive externality', True),
      ('too much education, because of a positive externality', False),
      ('too little education, because of a negative externality', False),
      ('too much education, because of a negative externality', False),
      ('the allocatively efficient quantity of education', False)]),
]


def upgrade():
    conn = op.get_bind()
    one = lambda sql, **kw: conn.execute(sa.text(sql), kw).scalar()
    run = lambda sql, **kw: conn.execute(sa.text(sql), kw)

    chapter_id = one("SELECT id FROM chapter WHERE name = :n", n=CHAPTER)
    if chapter_id is None:
        return

    def topic(name, chapter=chapter_id):
        found = one("SELECT id FROM question_topic WHERE chapter_id = :c AND name = :n", c=chapter, n=name)
        if found is None:
            found = one("INSERT INTO question_topic (name, chapter_id) VALUES (:n, :c) RETURNING id", n=name, c=chapter)
        return found

    def progress_counts(qids):
        return conn.execute(sa.text(
            "SELECT user_id, count(*), sum(CASE WHEN is_correct THEN 1 ELSE 0 END) FROM user_performance "
            "WHERE question_id = ANY(:q) GROUP BY user_id"), {'q': list(qids)}).all()

    def take_out(qids, from_topic):
        for user_id, asked, correct in progress_counts(qids):
            run("UPDATE user_topic_progress SET questions_asked = GREATEST(questions_asked - :a, 0), "
                "answered_correctly = GREATEST(LEAST(answered_correctly - :r, questions_asked - :a), 0) "
                "WHERE user_id = :u AND topic_id = :t", a=asked, r=correct, u=user_id, t=from_topic)
        run("DELETE FROM user_topic_progress WHERE topic_id = :t AND questions_asked = 0", t=from_topic)

    def move(qids, from_topic, to_topic):
        if not qids:
            return
        for user_id, asked, correct in progress_counts(qids):
            updated = run("UPDATE user_topic_progress SET questions_asked = questions_asked + :a, "
                          "answered_correctly = answered_correctly + :r WHERE user_id = :u AND topic_id = :t",
                          a=asked, r=correct, u=user_id, t=to_topic).rowcount
            if not updated:
                run("INSERT INTO user_topic_progress (user_id, topic_id, questions_asked, answered_correctly) "
                    "VALUES (:u, :t, :a, :r)", u=user_id, t=to_topic, a=asked, r=correct)
        take_out(qids, from_topic)
        run("UPDATE question SET topic_id = :t WHERE id = ANY(:q)", t=to_topic, q=list(qids))

    def ids(sql, **kw):
        return [r[0] for r in conn.execute(sa.text(sql), kw).all()]

    # Rename (progress stays with the topic id), add one topic
    run("UPDATE question_topic SET name = :new WHERE chapter_id = :c AND name = :old",
        new=TOPICS['mf'], old=OLD_TOPIC, c=chapter_id)
    topics = {key: topic(name) for key, name in TOPICS.items()}

    # Saved for later chapters: delete with answers and progress
    saved = ids("SELECT id FROM question WHERE chapter_id = :c AND text = ANY(:t)",
                c=chapter_id, t=[s[0] for s in SAVED])
    if saved:
        take_out(saved, topics['mf'])
        run("DELETE FROM user_performance WHERE question_id = ANY(:q)", q=saved)
        run("DELETE FROM answer WHERE question_id = ANY(:q)", q=saved)
        run("DELETE FROM question WHERE id = ANY(:q)", q=saved)

    # MSB = MSC question to 5.2
    to_chapter = one("SELECT id FROM chapter WHERE name = :n", n=TO_5_2['chapter'])
    if to_chapter is not None:
        qids = ids("SELECT id FROM question WHERE chapter_id = :c AND text = :t", c=chapter_id, t=TO_5_2['text'])
        if qids:
            move(qids, topics['mf'], topic(TO_5_2['topic'], to_chapter))
            run("UPDATE question SET chapter_id = :c, video_start = :v WHERE id = ANY(:q)",
                c=to_chapter, v=TO_5_2['video_start'], q=qids)

    # Four questions to "Sources of Market Failure"
    for text in MOVING:
        qids = ids("SELECT id FROM question WHERE chapter_id = :c AND topic_id = :f AND text = :t",
                   c=chapter_id, f=topics['mf'], t=text)
        move(qids, topics['mf'], topics['src'])

    # New questions (skipped if already there)
    for which, text, start, answers in NEW_QUESTIONS:
        if one("SELECT count(*) FROM question WHERE chapter_id = :c AND text = :t", c=chapter_id, t=text):
            continue
        qid = one("INSERT INTO question (text, chapter_id, topic_id, video_start) "
                  "VALUES (:t, :c, :tp, :v) RETURNING id",
                  t=text, c=chapter_id, tp=topics[which], v=start)
        for answer, correct in answers:
            run("INSERT INTO answer (text, question_id, is_correct) VALUES (:t, :q, :c)", t=answer, q=qid, c=correct)


def downgrade():
    # Not reversible once students have answered the new questions; restore from a backup if needed.
    pass
