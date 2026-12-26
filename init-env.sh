#!/bin/sh
set -eu
umask 077
set -C
admin=$(openssl rand -hex 32)
app=$(openssl rand -hex 32)
printf 'POSTGRES_PASSWORD=%s\nAPP_DB_PASSWORD=%s\nOPENAI_API_KEY=\n' "$admin" "$app" > .env
