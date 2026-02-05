#!/bin/bash

PYTHON_PATH="/usr/bin/python3"
SCRIPT_PATH="/path/to/resource_monitor.py"

# Ensure the variable exists
if [ -z "$EMAIL_PASSWORD" ]; then
    echo "ERROR: EMAIL_PASSWORD environment variable is not set."
    exit 1
fi

# Build the cron entry
CRON_ENTRY="EMAIL_PASSWORD=$EMAIL_PASSWORD
*/5 * * * * $PYTHON_PATH $SCRIPT_PATH"

# Install the cron job (remove old one, add new one)
(
  crontab -l 2>/dev/null | grep -v "$SCRIPT_PATH"
  echo "$CRON_ENTRY"
) | crontab -

echo "Cron entry added using EMAIL_PASSWORD from environment."