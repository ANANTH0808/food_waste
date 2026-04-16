#!/usr/bin/env bash
# Render build script

set -o errexit

pip install -r requirements.txt

python manage.py collectstatic --no-input

# On PostgreSQL (Render), wipe the public schema so every deploy starts
# with a clean migration state — avoids InconsistentMigrationHistory errors.
# On SQLite (local dev), DATABASE_URL is not set so this block is skipped.
if [ -n "$DATABASE_URL" ]; then
    python - <<'EOF'
import os, django
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'foodwaste.settings')
django.setup()
from django.db import connection
with connection.cursor() as c:
    c.execute("DROP SCHEMA public CASCADE")
    c.execute("CREATE SCHEMA public")
    c.execute("GRANT ALL ON SCHEMA public TO PUBLIC")
print("Database schema reset.")
EOF
fi

python manage.py migrate

python manage.py seed_data --keep
