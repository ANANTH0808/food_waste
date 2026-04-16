#!/usr/bin/env bash
# Render build script — runs before the server starts

set -o errexit   # exit immediately if any command fails

pip install -r requirements.txt

python manage.py collectstatic --no-input

python manage.py migrate

# Load demo data only if the database is empty (safe to run on every deploy)
python manage.py seed_data --keep
