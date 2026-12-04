"""FRQ AI grading: frq_grade_usage table (per-student daily limit and monthly budget)

Revision ID: b3d9e5a1c7f4
Revises: a1f7c3e9d5b2
Create Date: 2026-12-04
"""
from alembic import op
import sqlalchemy as sa

revision = 'b3d9e5a1c7f4'
down_revision = 'a1f7c3e9d5b2'
branch_labels = None
depends_on = None


def upgrade():
    if sa.inspect(op.get_bind()).has_table('frq_grade_usage'):
        return
    op.create_table(
        'frq_grade_usage',
        sa.Column('id', sa.Integer(), primary_key=True),
        sa.Column('user_id', sa.Integer(), sa.ForeignKey('user.id', name='frq_usage_user_id'), nullable=False),
        sa.Column('frq_id', sa.Integer(), sa.ForeignKey('frq.id', name='frq_usage_frq_id'), nullable=False),
        sa.Column('model', sa.String(length=50), nullable=False),
        sa.Column('cost_usd', sa.Float(), nullable=False),
        sa.Column('created_at', sa.DateTime(), nullable=False),
    )
    op.create_index('ix_frq_grade_usage_user_id', 'frq_grade_usage', ['user_id'])
    op.create_index('ix_frq_grade_usage_created_at', 'frq_grade_usage', ['created_at'])


def downgrade():
    pass
