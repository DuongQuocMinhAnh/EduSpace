"""Add profile and account status, preserving existing accounts."""
from alembic import op
import sqlalchemy as sa

revision = "0002_user_profile"
down_revision = "0001_create_users_table"
branch_labels = depends_on = None


def upgrade():
    op.add_column("users", sa.Column("avatar_url", sa.String(2048)))
    op.add_column("users", sa.Column("is_active", sa.Boolean(), nullable=False, server_default=sa.true()))
    op.add_column("users", sa.Column("updated_at", sa.DateTime(timezone=True)))
    op.execute("UPDATE users SET updated_at = created_at")
    with op.batch_alter_table("users") as batch:
        batch.alter_column("updated_at", existing_type=sa.DateTime(timezone=True),
                           nullable=False, server_default=sa.func.now())


def downgrade():
    with op.batch_alter_table("users") as batch:
        for name in ("updated_at", "is_active", "avatar_url"):
            batch.drop_column(name)
