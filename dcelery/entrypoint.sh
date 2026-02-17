#!/bin/ash
set -e

# Apply database migrations
echo "Applying database migrations"
python manage.py migrate --noinput

# exec the command
echo "Executing command: $@"
exec "$@"