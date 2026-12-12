# 1. Overview

## How it fits together

![Connection scheme](images/connection-scheme.svg)

One button press starts two things in parallel:

1. **Events** – the Dahua integration receives the button press (`BackKeyLight`), the
   snapshot and the RTSP video over the local HTTP/CGI API and RTSP (port 554).
2. **SIP call** – the doorbell (8001) calls ring group **200** on the Asterisk add-on
   (UDP 5060).
3. The automation `doorbell_ring` plays the **music bell** on the Pi speaker (VLC add-on) …
4. … and sends a **photo, a 6-second video and Open door / Ignore buttons** to Telegram.
5. Asterisk rings **Linphone** on the Android phone (301) and, optionally, on the panel (302).
6. SIP Core shows the **call popup** with the doorbell camera in the Home Assistant
   dashboard on the **SMT156 panel** (Home Assistant user, ext 101).
7. **Open door** from Telegram, the popup or the dashboard goes back through the Dahua
   integration to the doorbell's lock relay.

All devices are on one home network through the switch. The internet is only used for
Telegram; from outside the home, use a VPN — no port forwarding.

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
