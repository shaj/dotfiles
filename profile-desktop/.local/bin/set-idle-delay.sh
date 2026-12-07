#!/bin/bash
# idle-delay для текущей GNOME-сессии пользователя
target="${1:-3600}"

# адрес шины из окружения gnome-shell (работает под systemd --user и без него)
addr=$(pgrep -u "$USER" gnome-shell | head -n1 | xargs -r cat /proc/$(pgrep -u "$USER" gnome-shell | head -n1)/environ 2>/dev/null \
        | tr '\0' '\n' | grep '^DBUS_SESSION_BUS_ADDRESS=' | cut -d= -f2-)

if [ -z "$addr" ]; then
  echo "gnome-shell не найден" >&2
  exit 1
fi

DBUS_SESSION_BUS_ADDRESS="$addr" /usr/bin/gsettings set org.gnome.desktop.session idle-delay "$target"
