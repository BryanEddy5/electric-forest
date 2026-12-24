#!/bin/bash
# Drive Bryan's iPhone through iPhone Mirroring. Runs on the Mac that mirrors the phone (the home Mac), also over ssh.
#   phone.sh check | win | tap X Y | swipe X1 Y1 X2 Y2 | scroll DY | type TEXT | key CODE [cmd]
# X and Y are fractions (0 to 1) of the iPhone Mirroring window. Prints the driver's answer, then the path of a
# picture of the window taken afterwards: look at it before the next step.
# The driver runs as a child of kitty, which holds the Accessibility and Screen Recording permissions.
set -u
here="$(cd "$(dirname "$0")" && pwd)"
W="${PHONE_DIR:-$HOME/.cache/electric-forest-phone}"
KITTEN="${KITTEN:-/Applications/kitty.app/Contents/MacOS/kitten}"
mkdir -p "$W"; chmod 700 "$W"

if [ "${1:-}" = "--child" ]; then
  cd "$W" || exit 1
  a=(); while IFS= read -r -d '' x; do a+=("$x"); done < args
  ./phone "${a[@]}" > out 2>&1; echo $? > rc
  if [ "${a[0]}" != check ]; then
    sleep "${WAIT:-1.8}"
    id="$(./phone win | cut -d' ' -f1)"
    case "$id" in ''|*[!0-9]*) ;; *) /usr/sbin/screencapture -x -o -l "$id" shot.png ;; esac
  fi
  touch done
  exit 0
fi

[ $# -gt 0 ] || set -- check
if [ ! -x "$W/phone" ] || [ "$here/phone.swift" -nt "$W/phone" ]; then
  swiftc -O "$here/phone.swift" -o "$W/phone" || exit 1
fi
rm -f "$W/out" "$W/rc" "$W/done" "$W/shot.png"
printf '%s\0' "$@" > "$W/args"
ok=""
for s in /tmp/kitty-*; do
  [ -S "$s" ] || continue
  if "$KITTEN" @ --to "unix:$s" launch --type=background /usr/bin/env PHONE_DIR="$W" /bin/bash "$here/phone.sh" --child >/dev/null 2>&1; then ok=1; break; fi
done
[ -n "$ok" ] || { echo "no kitty answered on this Mac"; exit 1; }
for _ in $(seq 80); do [ -f "$W/done" ] && break; sleep 0.25; done
[ -f "$W/done" ] || { echo "timed out"; exit 1; }
cat "$W/out"
[ -f "$W/shot.png" ] && echo "$W/shot.png"
exit "$(cat "$W/rc")"
