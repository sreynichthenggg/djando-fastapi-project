"""add priority to todo

Revision ID: 4e5ff95b2f63
Revises: 0001
Create Date: 2026-03-06 12:16:39.943660

"""

from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = "4e5ff95b2f63"
down_revision: Union[str, Sequence[str], None] = "0001"
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    """Upgrade schema."""
    op.add_column(
        "todos",
        sa.Column("priority", sa.Integer(), nullable=False, server_default="0"),
    )
    op.alter_column("todos", "priority", server_default=None)


def downgrade() -> None:
    """Downgrade schema."""
    op.drop_column("todos", "priority")
