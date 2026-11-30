#!/usr/bin/env bash
set -Eeuo pipefail

NOVA_PASSWORD_FILE="${NOVA_PASSWORD_FILE:-/run/secrets/nova_password}"
FINAL_FLAG_FILE="${NIGHTFALL_FLAG_FILE:-/run/secrets/final_flag}"

for secret_file in "$NOVA_PASSWORD_FILE" "$FINAL_FLAG_FILE"; do
  if [[ ! -s "$secret_file" ]]; then
    echo "Required runtime secret is missing: $secret_file" >&2
    exit 1
  fi
done

nova_password="$(<"$NOVA_PASSWORD_FILE")"
final_flag="$(<"$FINAL_FLAG_FILE")"

if [[ -z "$nova_password" || -z "$final_flag" ]]; then
  echo "Runtime secrets must not be empty." >&2
  exit 1
fi

printf 'nova:%s\n' "$nova_password" | chpasswd
printf '%s' "$final_flag" | base64 | tr -d '\n' > /root/nightfall.txt
chmod 0600 /root/nightfall.txt
unset nova_password final_flag

exec /usr/sbin/sshd -D -e
