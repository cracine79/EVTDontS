"""FRQ graph parts: graph builder setup on frq, kind and check on frq_part

Graph FRQs (Unit 4 on) are answered partly on the graph builder. frq.graph holds the builder setup;
frq_part.kind says whether a part is typed ('text') or answered on the graph ('graph'), and
frq_part.check holds the rule a graph part is scored by.

Revision ID: b7e1c4a9d2f3
Revises: f8b2d6a4c1e9
Create Date: 2026-12-04
"""
from alembic import op
import sqlalchemy as sa

revision = 'b7e1c4a9d2f3'
down_revision = 'f8b2d6a4c1e9'
branch_labels = None
depends_on = None


def upgrade():
    with op.batch_alter_table('frq') as batch:
        batch.add_column(sa.Column('graph', sa.JSON(), nullable=True))
    with op.batch_alter_table('frq_part') as batch:
        batch.add_column(sa.Column('kind', sa.String(length=10), nullable=False, server_default='text'))
        batch.add_column(sa.Column('check', sa.JSON(), nullable=True))


def downgrade():
    with op.batch_alter_table('frq_part') as batch:
        batch.drop_column('check')
        batch.drop_column('kind')
    with op.batch_alter_table('frq') as batch:
        batch.drop_column('graph')
