"""Chapter 2.5 FRQs: three FRQs, fourteen points

Approved in the "Chapter 2.5 FRQ Review" doc (2026-12-06): supply up with demand down left to the quiz, 1(e) needs
both shifts as the reason, 3(a) keeps "must have", 3(d) dropped. FRQ 1 (salmon) is on the graph builder: students
label equilibrium, shift demand right and supply left (any amounts), mark where their D_2 crosses their S_2, then type
that price rises and that the change in quantity is indeterminate. FRQ 2 (strawberries) is typed, both curves
increasing; FRQ 3 (movie tickets) works backward from a table of prices and quantities. Parts are tagged with the 2.5
topics so scores count toward topic mastery.

Matched by chapter and topic name (ids differ between local and live databases); every step is a
no-op once applied.

Revision ID: e2c6a9f4b7d1
Revises: d8b4f2a6c3e1
Create Date: 2026-12-06
"""
from alembic import op
import sqlalchemy as sa

revision = 'e2c6a9f4b7d1'
down_revision = 'd8b4f2a6c3e1'
branch_labels = None
depends_on = None

CHAPTER = '2.5 Simultaneous Shifts to Supply and Demand'
PREDICT = 'Predicting Price and Quantity'
GRAPH = 'Simultaneous Shifts on a Graph'
BACKWARD = 'Working Backward from Price and Quantity'

REASON_NOTE = ' The curve, the direction and the reason are all needed; a shift with no reason does not earn the point.'
GRAPH_CONSISTENCY = (" Consistency: judge from the shifts in the student's graph; if they shifted a curve the wrong "
                     'way, the answer that fits their two shifts earns the point. Reading the graph summary: a '
                     'curve drawn up from D_1 is an increase in demand; a curve drawn up from S_1 is a DECREASE in '
                     'supply (a leftward shift), and a curve drawn down from S_1 is an INCREASE in supply (a '
                     'rightward shift).')

# Demand P = 18 − 0.1Q, Supply P = 6 + 0.1Q: equilibrium $12, 60. Example D_2 shifted up $4 (P = 22 − 0.1Q) and
# S_2 shifted up $2 (P = 8 + 0.1Q): new equilibrium $15, 70.
SALMON_GRAPH = {
    'x': {'max': 120, 'step': 10},
    'y': {'max': 20, 'step': 1, 'prefix': '$'},
    'curves': [{'id': 'D', 'a': 18, 'b': -0.1}, {'id': 'S', 'a': 6, 'b': 0.1}],
    'labels': {
        'axisY': ['Price', 'Quantity'],
        'axisX': ['Quantity', 'Price'],
        'curve': ['D_1', 'D_2', 'S_1', 'S_2'],
        'price': ['P_1', 'P_2'],
        'qty': ['Q_1', 'Q_2'],
    },
    'labelHelp': {'P_1': 'original equilibrium price', 'Q_1': 'original equilibrium quantity',
                  'P_2': 'new equilibrium price', 'Q_2': 'new equilibrium quantity',
                  'D_1': 'original demand curve', 'D_2': 'new demand curve',
                  'S_1': 'original supply curve', 'S_2': 'new supply curve'},
    'shades': [],
    'derived': {
        'E0': {'cross': ['D', 'S'], 'desc': 'Original equilibrium, where D1 crosses S1'},
        'D2': {'shiftOf': 'D', 'dir': 'up', 'label': 'D_2'},
        'S2': {'shiftOf': 'S', 'dir': 'up', 'label': 'S_2'},
        'E1': {'cross': ['D2', 'S2'], 'desc': "New equilibrium, where the student's D2 crosses their S2"},
    },
    'example': {
        'axes': {'x': 'Quantity', 'y': 'Price'},
        'curves': [
            {'id': 'D', 'base': 'D', 'a': 18, 'b': -0.1, 'label': 'D_1'},
            {'id': 'S', 'base': 'S', 'a': 6, 'b': 0.1, 'label': 'S_1'},
            {'id': 'c1', 'of': 'D', 'a': 22, 'b': -0.1, 'label': 'D_2'},
            {'id': 'c2', 'of': 'S', 'a': 8, 'b': 0.1, 'label': 'S_2'},
        ],
        'points': [{'q': 60, 'p': 12}, {'q': 70, 'p': 15}],
        'priceLabels': {'12.00': 'P_1', '15.00': 'P_2'},
        'qtyLabels': {'60.00': 'Q_1', '70.00': 'Q_2'},
        'shades': [],
        'nextId': 3,
    },
}

TICKETS_TABLE = {
    'type': 'table',
    'caption': 'Movie tickets: equilibrium price and quantity',
    'columns': ['Month', 'Price', 'Tickets sold'],
    'rows': [['1', '$12', '1,000'],
             ['2', '$10', '1,200'],
             ['3', '$10', '900']],
}

# Parts: (label, topic, rewatch seconds, prompt, rubric, sample that earns, sample that does not, kind, check)
FRQS = [
    {
        'title': 'Salmon',
        'stem': 'The market for salmon in a country is perfectly competitive and is in equilibrium. The graph shows '
                'the weekly market demand and supply curves for salmon.',
        'graph': SALMON_GRAPH,
        'parts': [
            ('a', GRAPH, 388,
             'Label both axes and both curves (D_1 and S_1). Mark the equilibrium point, and label the equilibrium '
             'price P_1 and the equilibrium quantity Q_1.',
             'Axes labeled Price and Quantity; the downward curve labeled D_1 and the upward curve labeled S_1; the '
             'equilibrium ($12, 60) marked and labeled P_1 and Q_1.',
             'All labels in place, with the point marked at 60 and $12.',
             'Curves labeled the wrong way round, or Q_1 placed at a quantity other than 60.',
             'graph', {'type': 'labels', 'axes': {'x': 'Quantity', 'y': 'Price'},
                       'curves': {'D': 'D_1', 'S': 'S_1'}, 'point': 'E0', 'price': 'P_1', 'qty': 'Q_1'}),
            ('b', GRAPH, 494,
             'A widely reported study finds that eating salmon is good for heart health. Show the effect on the '
             'graph, and label the new curve D_2.',
             'Demand shifted to the right by any amount, with the new curve labeled D_2.',
             'Any rightward shift of the demand curve, labeled D_2.',
             'Shifted to the left, or the supply curve shifted instead.',
             'graph', {'type': 'shift', 'curve': 'D2', 'label': 'D_2', 'baseName': 'D_1',
                       'msgs': {'wrongCurve': 'The study changes how much buyers want salmon, so this part shifts '
                                              'D<sub>1</sub>. Shift D<sub>1</sub> to the right.',
                                'wrongDir': 'The study makes buyers want more salmon, so demand increases: shift '
                                            'D<sub>1</sub> to the right.',
                                'ok': 'Demand shifted right and labeled D<sub>2</sub>.'}}),
            ('c', GRAPH, 494,
             'At the same time, a disease kills many salmon at fish farms. Show the effect on the graph, and label '
             'the new curve S_2.',
             'Supply shifted to the left (up) by any amount, with the new curve labeled S_2.',
             'Any leftward shift of the supply curve, labeled S_2.',
             'Shifted to the right.',
             'graph', {'type': 'shift', 'curve': 'S2', 'label': 'S_2', 'baseName': 'S_1',
                       'msgs': {'wrongCurve': 'The disease changes how many salmon farms can sell, so this part '
                                              'shifts S<sub>1</sub>. Shift S<sub>1</sub> to the left.',
                                'wrongDir': 'Fewer salmon can be raised, so supply decreases: shift S<sub>1</sub> '
                                            'to the left.',
                                'ok': 'Supply shifted left and labeled S<sub>2</sub>.'}}),
            ('d', GRAPH, 494,
             'Mark the new equilibrium point, and label the new equilibrium price P_2 and the new equilibrium '
             'quantity Q_2.',
             "The point where the student's own D_2 crosses their own S_2 marked, with that price labeled P_2 and "
             'that quantity labeled Q_2.',
             'A point where D_2 crosses S_2, labeled P_2 and Q_2.',
             'A point where D_2 crosses S_1.',
             'graph', {'type': 'point', 'point': 'E1', 'price': 'P_2', 'qty': 'Q_2',
                       'where': 'where D_2 crosses S_2'}),
            ('e', PREDICT, 315,
             'Compared with P_1, what happens to the equilibrium price? Explain using the effect of each shift.',
             'The price rises, because the increase in demand and the decrease in supply both push the price up. '
             'The direction and a reason naming both shifts are needed; a reason that names only one shift (for '
             'example "because demand increased") does not earn the point. "Both shifts raise the price" counts '
             'as naming both shifts: the student does not have to say again which shifts they were.' + GRAPH_CONSISTENCY + ' For example, if '
             'the student shifted both D_1 and S_1 to the right, "the change in price cannot be known, because the '
             'demand increase pushes it up and the supply increase pushes it down" earns the point, even though '
             'their own P_2 happens to be higher or lower than P_1.',
             'Price rises. More demand pushes price up, and less supply also pushes price up.',
             '"Price rises because demand increased." (only one shift)',
             'text', None),
            ('f', PREDICT, 315,
             'Your graph shows one possible new quantity. Can you be certain what happens to the equilibrium '
             'quantity? Explain.',
             'No: the change in quantity is indeterminate, because the increase in demand pushes quantity up while '
             'the decrease in supply pushes it down, so the result depends on the relative sizes of the shifts. '
             '"No" (or "indeterminate" / "it depends") plus either the opposite pushes or the relative sizes of '
             'the shifts is needed. Reading the quantity change off the graph ("quantity rises") does not earn the '
             'point.' + GRAPH_CONSISTENCY,
             'No. Demand rising raises quantity but supply falling lowers it, so it depends on which shift is bigger.',
             '"Quantity rises, as my graph shows."',
             'text', None),
        ],
    },
    {
        'title': 'Strawberries',
        'stem': 'The market for strawberries in a country is perfectly competitive and is in equilibrium.',
        'parts': [
            ('a', PREDICT, 41,
             'A news report says strawberries help prevent colds, and more people want to eat them. Which curve '
             'shifts, and in which direction? Explain.',
             "Demand increases (shifts right), because buyers' preferences change, so they want more strawberries "
             'at every price. "Demand increases" and "demand shifts right" both name the shift.' + REASON_NOTE,
             'Demand shifts right because people now like strawberries more.',
             '"Demand increases." (no reason), or "supply increases."',
             'text', None),
            ('b', PREDICT, 41,
             'At the same time, ideal weather produces a very large strawberry harvest. Which curve shifts, and in '
             'which direction? Explain.',
             'Supply increases (shifts right), because good weather lets growers produce more at every price. '
             '"Supply increases" and "supply shifts right" both name the shift.' + REASON_NOTE,
             'Supply shifts right. Good weather means farmers grow more.',
             '"Supply increases." (no reason), or "demand increases because they are cheaper."',
             'text', None),
            ('c', PREDICT, 223,
             'What happens to the equilibrium quantity of strawberries? Explain.',
             'The quantity rises, because the increase in demand and the increase in supply both push quantity up. '
             'The direction and the reason are needed. Consistency: if (a) or (b) named different shifts, the '
             'answer that fits those two shifts earns the point.',
             'Quantity rises, since both shifts raise quantity.',
             '"Quantity rises." (no reason)',
             'text', None),
            ('d', PREDICT, 223,
             'Can you be certain what happens to the equilibrium price? Explain.',
             'No (indeterminate), because the increase in demand pushes the price up while the increase in supply '
             'pushes it down. "No" plus the opposite pushes (or "it depends on which shift is bigger") is needed. '
             'Consistency: if (a) or (b) named different shifts, the answer that fits those two shifts earns the '
             'point.',
             'No. Demand going up raises price, supply going up lowers it, so it depends on which is bigger.',
             '"Price falls because supply increased."',
             'text', None),
            ('e', PREDICT, 354,
             'Suppose the increase in supply is much larger than the increase in demand. What happens to the '
             'equilibrium price?',
             'The price falls. Consistency: if (a) or (b) named different shifts, the answer that fits those shifts '
             'earns the point.',
             'Price falls.',
             '"Price rises." or "Can\'t tell."',
             'text', None),
        ],
    },
    {
        'title': 'Movie tickets',
        'stem': 'The market for movie tickets in a town is perfectly competitive. The table shows the equilibrium '
                'price and quantity in three months.',
        'figure': TICKETS_TABLE,
        'parts': [
            ('a', BACKWARD, 354,
             'From Month 1 to Month 2, which curve must have shifted, and in which direction? Explain.',
             'Supply increased (shifted right), because the price fell while the quantity rose, and only an increase '
             'in supply pushes price down and quantity up. The curve, the direction and the reason are all needed; '
             '"Supply increased" with no reason does not earn the point. The reason must be written in the answer '
             'itself; do not supply it for the student.',
             'Supply increased. Price went down but quantity went up, which only a supply increase does.',
             '"Demand decreased because price fell."',
             'text', None),
            ('b', BACKWARD, 280,
             'Could the change from Month 1 to Month 2 have been caused by demand and supply both decreasing? '
             'Explain.',
             'No, because if both decrease, the equilibrium quantity must fall, but quantity rose (1,000 to 1,200). '
             '"No" plus the quantity reason is needed; a reason about the price alone does not earn the point, '
             'because a decrease in both can lower the price.',
             'No. If both fell, fewer tickets would be sold, but more were sold.',
             '"No, because price fell."',
             'text', None),
            ('c', BACKWARD, 280,
             'From Month 2 to Month 3, the price stayed at $10 and quantity fell. What changes in demand and supply '
             'could have caused this?',
             'Demand and supply both decreased. Both curves and both directions are needed. Extra detail that is '
             'correct (for example, that the two shifts were about the same size) does not cost the point.',
             'Both demand and supply decreased.',
             '"Demand decreased." (only one curve; that would lower the price too)',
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
