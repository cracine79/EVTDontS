"""Quiz page cartoons for 2.1 and 2.1a

  * 2.1: student baffled that price goes on the vertical axis (law of demand)
  * 2.1a: movers hauling the whole demand curve after an income rise (shift vs. movement along)

Matched by chapter name (ids differ between local and live databases); each step is a no-op once applied.

Revision ID: e3b9d5f1a7c4
Revises: c7a1e5f9b3d2
Create Date: 2026-12-04
"""
from alembic import op
import sqlalchemy as sa

revision = 'e3b9d5f1a7c4'
down_revision = 'c7a1e5f9b3d2'
branch_labels = None
depends_on = None

CARTOONS = {
    '2.1 Demand Introduced':
        'https://evtds-seeds.s3.us-east-2.amazonaws.com/Demand+cartoon.jpeg',
    '2.1a Non-Price Determinants of Demand':
        'https://evtds-seeds.s3.us-east-2.amazonaws.com/Shifts+to+demand.jpeg',
}


def upgrade():
    conn = op.get_bind()
    for chapter, url in CARTOONS.items():
        conn.execute(sa.text("UPDATE chapter SET quiz_blurb_img_url = :u WHERE name = :n"), {'u': url, 'n': chapter})


def downgrade():
    pass
