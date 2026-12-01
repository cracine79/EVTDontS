"""Quiz page cartoons for chapters that had none

  * 1.4b: steelworkers filming a Titanic sunset (bowed-out PPF)
  * 1.5a: castaways comparing opportunity costs

Matched by chapter name (ids differ between local and live databases); each step is a no-op once applied.

Revision ID: c7a1e5f9b3d2
Revises: b4f8d2a6e1c9
Create Date: 2026-12-01
"""
from alembic import op
import sqlalchemy as sa

revision = 'c7a1e5f9b3d2'
down_revision = 'b4f8d2a6e1c9'
branch_labels = None
depends_on = None

CARTOONS = {
    '1.4b Opportunity Cost and the PPF':
        'https://evtds-seeds.s3.us-east-2.amazonaws.com/Steelworkers+Film+a+Titanic+Sunset.png',
    '1.5a Answering AP and University Level Comparative Advantage Questions':
        'https://evtds-seeds.s3.us-east-2.amazonaws.com/Castaway+Opportunity+Costs.png',
}


def upgrade():
    conn = op.get_bind()
    for chapter, url in CARTOONS.items():
        conn.execute(sa.text("UPDATE chapter SET quiz_blurb_img_url = :u WHERE name = :n"), {'u': url, 'n': chapter})


def downgrade():
    pass
