"""create_users_table

Revision ID: 86baeb12f901
Revises: df0aaa37e912
Create Date: 2025-08-17 06:55:50.653244

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = '86baeb12f901'
down_revision: Union[str, Sequence[str], None] = 'df0aaa37e912'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    """Upgrade schema."""
    pass


def downgrade() -> None:
    """Downgrade schema."""
    pass
