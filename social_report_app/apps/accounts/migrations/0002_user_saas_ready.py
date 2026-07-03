import uuid

import django.utils.timezone
from django.db import migrations, models

FORWARD_SQL = """
ALTER TABLE accounts_user ADD COLUMN created_at TIMESTAMP WITH TIME ZONE;
ALTER TABLE accounts_user ADD COLUMN updated_at TIMESTAMP WITH TIME ZONE;
UPDATE accounts_user SET created_at = date_joined, updated_at = date_joined;
ALTER TABLE accounts_user ALTER COLUMN created_at SET NOT NULL;
ALTER TABLE accounts_user ALTER COLUMN updated_at SET NOT NULL;

ALTER TABLE accounts_user ADD COLUMN uuid_tmp UUID;
UPDATE accounts_user SET uuid_tmp = gen_random_uuid();
ALTER TABLE accounts_user ALTER COLUMN uuid_tmp SET NOT NULL;

ALTER TABLE accounts_user_groups ADD COLUMN user_uuid UUID;
UPDATE accounts_user_groups g
SET user_uuid = u.uuid_tmp
FROM accounts_user u
WHERE g.user_id = u.id;
ALTER TABLE accounts_user_groups ALTER COLUMN user_uuid SET NOT NULL;

ALTER TABLE accounts_user_user_permissions ADD COLUMN user_uuid UUID;
UPDATE accounts_user_user_permissions p
SET user_uuid = u.uuid_tmp
FROM accounts_user u
WHERE p.user_id = u.id;
ALTER TABLE accounts_user_user_permissions ALTER COLUMN user_uuid SET NOT NULL;

ALTER TABLE django_admin_log ADD COLUMN user_uuid UUID;
UPDATE django_admin_log l
SET user_uuid = u.uuid_tmp
FROM accounts_user u
WHERE l.user_id = u.id;

ALTER TABLE accounts_user_groups
DROP CONSTRAINT accounts_user_groups_user_id_52b62117_fk_accounts_user_id;
ALTER TABLE accounts_user_user_permissions
DROP CONSTRAINT accounts_user_user_p_user_id_e4f0a161_fk_accounts_;
ALTER TABLE django_admin_log
DROP CONSTRAINT django_admin_log_user_id_c564eba6_fk_accounts_user_id;

ALTER TABLE accounts_user DROP CONSTRAINT accounts_user_pkey;
ALTER TABLE accounts_user DROP COLUMN id;
ALTER TABLE accounts_user RENAME COLUMN uuid_tmp TO id;
ALTER TABLE accounts_user ADD PRIMARY KEY (id);

ALTER TABLE accounts_user_groups DROP COLUMN user_id;
ALTER TABLE accounts_user_groups RENAME COLUMN user_uuid TO user_id;
ALTER TABLE accounts_user_user_permissions DROP COLUMN user_id;
ALTER TABLE accounts_user_user_permissions RENAME COLUMN user_uuid TO user_id;
ALTER TABLE django_admin_log DROP COLUMN user_id;
ALTER TABLE django_admin_log RENAME COLUMN user_uuid TO user_id;

ALTER TABLE accounts_user_groups
ADD CONSTRAINT accounts_user_groups_user_id_fk
FOREIGN KEY (user_id) REFERENCES accounts_user(id) DEFERRABLE INITIALLY DEFERRED;
ALTER TABLE accounts_user_user_permissions
ADD CONSTRAINT accounts_user_user_permissions_user_id_fk
FOREIGN KEY (user_id) REFERENCES accounts_user(id) DEFERRABLE INITIALLY DEFERRED;
ALTER TABLE django_admin_log
ADD CONSTRAINT django_admin_log_user_id_fk
FOREIGN KEY (user_id) REFERENCES accounts_user(id) DEFERRABLE INITIALLY DEFERRED;
"""


class Migration(migrations.Migration):

    dependencies = [
        ("accounts", "0001_initial"),
    ]

    operations = [
        migrations.SeparateDatabaseAndState(
            database_operations=[
                migrations.RunSQL(FORWARD_SQL, reverse_sql=migrations.RunSQL.noop),
            ],
            state_operations=[
                migrations.AlterField(
                    model_name="user",
                    name="id",
                    field=models.UUIDField(
                        default=uuid.uuid4,
                        editable=False,
                        primary_key=True,
                        serialize=False,
                    ),
                ),
                migrations.AlterField(
                    model_name="user",
                    name="email",
                    field=models.EmailField(db_index=True, max_length=254, unique=True),
                ),
                migrations.AddField(
                    model_name="user",
                    name="created_at",
                    field=models.DateTimeField(
                        auto_now_add=True,
                        default=django.utils.timezone.now,
                    ),
                    preserve_default=False,
                ),
                migrations.AddField(
                    model_name="user",
                    name="updated_at",
                    field=models.DateTimeField(
                        auto_now=True,
                        default=django.utils.timezone.now,
                    ),
                    preserve_default=False,
                ),
            ],
        ),
    ]
