# 1. Overview

## How it fits together

```
 Guest presses button
        │
        ▼
 ┌──────────────────┐   SIP call to 200    ┌──────────────────────────┐
 │ VTO2311R-WP      │ ───────────────────▶ │ Asterisk add-on (Pi)     │──▶ HA app / tablet popup (100, 101)
 │ (doorbell, 8000) │                      │ ring group 200           │──▶ Linphone phone/tablet (301, 302)
 └──────────────────┘                      └──────────────────────────┘
        │ events, snapshot, RTSP, open door (HTTP API)
        ▼
 ┌──────────────────────────────────────────────────────────────┐
 │ Home Assistant – Dahua integration (Videodoorbell)           │
 │  automation "doorbell_ring":                                 │
 │   • music bell on the Pi speaker (VLC add-on)                │
 │   • snapshot → Telegram with Open door / Ignore buttons      │
 │   • 6 s video → Telegram, files saved in /media/doorbell     │
 └──────────────────────────────────────────────────────────────┘
```

The SIP server is important twice: it lets the doorbell place a call (otherwise it
announces that it cannot connect to the server), and it makes the doorbell report the
button press to Home Assistant reliably.

## Files and where they go

| Repository file | Destination on the Pi |
|---|---|
| `homeassistant/configuration_additions.yaml` | merge into `/config/configuration.yaml` |
| `homeassistant/packages/doorbell.yaml` | `/config/packages/doorbell.yaml` |
| `homeassistant/packages/doorbell_sip.yaml` | `/config/packages/doorbell_sip.yaml` |
| `homeassistant/dashboards/*.yaml` | Dashboard → Add card → Manual |
| `homeassistant/www/sip-config.json` | `/config/www/sip-config.json` |
| `asterisk/addon_options.yaml` | Asterisk add-on → Configuration |
| `asterisk/custom/pjsip_custom.conf` | `/addon_configs/b35499aa_asterisk/asterisk/custom/` |
| `asterisk/custom/extensions_doorbell_ADD_TO_END.conf` | append to `custom/extensions.conf` (see guide 6) |
| `media/doorbell_sounds/*.mp3` | `/media/doorbell_sounds/` |
| (create empty) | `/media/doorbell/` for photos and videos |

## Features of the Home Assistant package

- Bell sound choice: `bell_party`, `bell_cartoon`, `bell_ragtime`, `chime_westminster`,
  `chime_dingdong` or `random`
- Volume slider, quieter bell at night (22:30–08:00)
- Do-not-disturb switch (no bell, Telegram still works)
- Daily ring counter
- Anti-spam: one notification per 20 seconds
- Telegram **Open door / Ignore** buttons; the caption is updated with who pressed it
- Optional Android "call-like" notification (Home Assistant Companion app)
- Automatic deletion of photos/videos older than 30 days

## Before you start

- Give the **doorbell** and the **Raspberry Pi** fixed IP addresses in your router.
- Update Home Assistant to **2026.11 or newer**.
- Make a Home Assistant backup.
