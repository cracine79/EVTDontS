"""Quiz page cartoons for 2.2, 2.2a, 2.3 and 2.6a

  * 2.2: farmers told the price by "the market" (sellers choose quantity, not price)
  * 2.2a: lemonade stand squeezed by pricier lemons (input costs up, supply shifts left)
  * 2.3: Supply and Demand on a date at Cafe Equilibrium, where the curves meet
  * 2.6a: game-show host can't sell Twinkie #9 after total utility peaked at #6

Matched by chapter name (ids differ between local and live databases); each step is a no-op once applied.

Revision ID: f4c8a2e6b1d9
Revises: e3b9d5f1a7c4
Create Date: 2026-12-04
"""
from alembic import op
import sqlalchemy as sa

revision = 'f4c8a2e6b1d9'
down_revision = 'e3b9d5f1a7c4'
branch_labels = None
depends_on = None

CARTOONS = {
    '2.2 Supply Introduced':
        'https://evtds-seeds.s3.us-east-2.amazonaws.com/supply+.png',
    '2.2a Non-Price Determinants of Supply':
        'https://evtds-seeds.s3.us-east-2.amazonaws.com/Shifts+to+supply.jpeg',
    '2.3 Supply and Demand in Equilibrium':
        'https://evtds-seeds.s3.us-east-2.amazonaws.com/equilibrium.jpeg',
    '2.6a Marginal Utility, Marginal Benefit, and Demand':
        'https://evtds-seeds.s3.us-east-2.amazonaws.com/Marginal+Benefit+and+Demand.jpeg',
}


def upgrade():
    conn = op.get_bind()
    for chapter, url in CARTOONS.items():
        conn.execute(sa.text("UPDATE chapter SET quiz_blurb_img_url = :u WHERE name = :n"), {'u': url, 'n': chapter})


def downgrade():
    pass
