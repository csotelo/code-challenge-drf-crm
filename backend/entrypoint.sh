#!/bin/bash
# drf-crm/backend/entrypoint.sh
# Ensures the Django project is initialized only if it doesn't exist on the volume.

PROJECT_NAME="drfcrm"
MANAGE_PY="/app/manage.py"

# Check if the manage.py file exists in the volume. 
# This indicates a previously initialized Django project.
if [ ! -f "$MANAGE_PY" ]; then
  echo "Initializing Django project: $PROJECT_NAME in /app/src ..."
  
  # Execute startproject:
  # The first argument is the project name.
  # The second argument (.) means: "create the project files in the current directory" (/app/src).
  # This correctly places manage.py and the drfcrm/ folder directly into the mounted volume.
  django-admin startproject $PROJECT_NAME /app
fi

exec "$@"