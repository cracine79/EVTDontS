"""4.4a FRQ 1(d) rubric: the student's own Q_S and Q_D labels win (consistency)

The grading test (owner-scored 2026-12-04) gave the point to a student who put the Q_D label on 40 and wrote
60 − 40 = 20. The old line also said "using the equilibrium quantity does not earn it", which Haiku read as
overriding consistency, helped by a non-earning example identical to that answer. This states which rule wins
and narrows the example to a correctly labeled graph. A no-op if the part is missing.

Revision ID: b8e4d2f6a1c3
Revises: a7d3f1c9e5b2
Create Date: 2026-12-04
"""
from alembic import op
import sqlalchemy as sa

revision = 'b8e4d2f6a1c3'
down_revision = 'a7d3f1c9e5b2'
branch_labels = None
depends_on = None

WORK_NOTE = (' Writing the calculation with the numbers (for example 60 − 20 = 40) counts as work shown; '
             'dollar signs and labels are not required. A correct number with no work does not earn the point.')

RUBRIC = ("40 lifeguards, with Q_S − Q_D (60 − 20) shown. Consistency: use the quantities the student labeled Q_S and "
          'Q_D in the points they marked (not the computed curve values), even if a label is in the wrong place. For example, a student whose graph labels 40 '
          'as Q_D and writes 60 − 40 = 20 earns the point. When the graph labels Q_D at 20, using the equilibrium '
          'quantity (60 − 40 = 20) does not earn it.' + WORK_NOTE)

SAMPLE_MISS = ('"60 − 40 = 20" from a student whose graph labels Q_D at 20 (used the equilibrium quantity instead '
               'of Q_D)')


def upgrade():
    op.get_bind().execute(sa.text("""
        UPDATE frq_part SET rubric = :r, sample_miss = :m
        WHERE label = 'd' AND frq_id IN (
            SELECT frq.id FROM frq JOIN chapter ON chapter.id = frq.chapter_id
            WHERE chapter.name = '4.4a Price Floors - Minimum Wage' AND frq.title = 'Lifeguards')
    """), {'r': RUBRIC, 'm': SAMPLE_MISS})


def downgrade():
    pass
