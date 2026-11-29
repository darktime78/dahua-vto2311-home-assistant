# 5. Telegram, music bell and the Home Assistant package

## 5.1 Telegram bot

1. Telegram: create a bot with **@BotFather**, copy the token.
2. Home Assistant: Settings → Devices & services → Add **Telegram bot** → platform
   **Polling** → paste the token.
3. Add your chat ID as an **allowed chat** (@userinfobot shows your ID). Only allowed
   chats can use the Open door button.
4. Developer tools → States, filter `notify.` → find your Telegram chat entity and put it
   in `packages/doorbell.yaml` instead of `notify.telegram_bot_CHANGE_ME` (2 places).

## 5.2 Speaker on the Raspberry Pi

Install the official **VLC** add-on (creates `media_player.vlc_telnet`) and select the
audio output (3.5 mm jack, USB or HDMI) in the add-on's Audio settings.

## 5.3 Bell sounds (`media/doorbell_sounds/`)

| File | Sound |
|---|---|
| `bell_party.mp3` (default) | bouncy marimba tune, bass, drums, claps, "ta-da!" chord |
| `bell_cartoon.mp3` | sneaky tiptoe tune, slide whistle, cartoon "boing!" |
| `bell_ragtime.mp3` | opening of *The Entertainer* (Joplin, 1902) on toy piano |
| `chime_westminster.mp3` | Westminster bell melody |
| `chime_dingdong.mp3` | classic two-tone ding-dong |
| `random` (option) | one of the three fun bells on each ring |

All sounds are loudness-normalized. Copy them to `/media/doorbell_sounds/`.
Regenerate or change them with the scripts in `tools/`.

## 5.4 Install the package

1. Merge `homeassistant/configuration_additions.yaml` into `/config/configuration.yaml`:
   ```yaml
   homeassistant:
     packages: !include_dir_named packages
     allowlist_external_dirs:
       - /media
       - /config/www
   ```
2. Copy `homeassistant/packages/doorbell.yaml` to `/config/packages/`.
3. Create the empty folder `/media/doorbell/`.
4. Restart Home Assistant.
5. Add the card from `homeassistant/dashboards/doorbell_card.yaml`.

## 5.5 What the package contains

| Item | Purpose |
|---|---|
| `input_boolean.doorbell_do_not_disturb` | no bell sound |
| `input_select.doorbell_chime` | choose the sound or `random` |
| `input_number.doorbell_chime_volume` | bell volume |
| `counter.doorbell_rings_today` | rings today (reset at midnight) |
| `shell_command.doorbell_cleanup` | delete files older than 30 days |
| automation `doorbell_ring` | bell + snapshot + Telegram photo + 6 s video |
| automation `doorbell_telegram_buttons` | Telegram Open door / Ignore |
| automation `doorbell_mobile_open` | open door from the optional phone notification |
| automation `doorbell_reset_counter` | midnight reset + cleanup |
| automation `doorbell_night_mode` | volume 25 % at 22:30, 70 % at 08:00 |

The ring automation triggers on the **Button Pressed** sensor and, as a fallback, on the
raw `dahua_event_received` / `BackKeyLight` event (State 1 or 2). It runs once per 20 s.

### Optional phone "call-like" alert

In `doorbell.yaml` there is a commented block for the Home Assistant Companion app
(`channel: alarm_stream` rings even in silent mode on Android). Uncomment it and set your
`notify.mobile_app_...` service.

## 5.6 Where the photos are

Media → My media → **doorbell** (folder `/media/doorbell/`). Files older than 30 days are
deleted automatically.
