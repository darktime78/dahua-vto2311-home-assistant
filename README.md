# Dahua VTO2311R-WP video doorbell + Home Assistant (Raspberry Pi 4)

A complete, local, cloud-free doorbell setup for **Home Assistant OS on a Raspberry Pi 4**
with a **Dahua VTO2311R-WP** (connected over a network switch).

When a guest presses the call button:

- 🎵 a **music bell** plays through a speaker on the Raspberry Pi (5 sounds, or random)
- 📸 **Telegram** gets a photo with **Open door / Ignore** buttons, then a 6-second video
- 💾 every photo and video is **saved on the Pi** (kept 30 days)
- 📞 the **Home Assistant app, the SMT156 wall panel and Linphone ring like a real call**
  through a SIP server on the Pi, and you can **talk to the guest** and **open the door**
- 🔒 the doorbell is **hardened**: firewall allowlist, no cloud, minimal services
- 🏠 **calls stay on the home network**: SIP accounts accept only `192.168.1.0/24`, no STUN/TURN

> Status: all configs are syntax-checked (YAML/JSON). Confirmed on the real system: the
> Dahua integration install, the doorbell registering to Asterisk as 8001, and the ring
> group 200 being called. Still to test: answering on Linphone / the SMT156 panel, the call
> popup, and the Home Assistant automations. Entity names and extension numbers may need adjusting — see each guide.

## Connection scheme

![Connection scheme: VTO2311R-WP → Home Assistant → SMT156 panel, Android phone, Telegram](docs/images/connection-scheme.svg)

PNG version: [docs/images/connection-scheme.png](docs/images/connection-scheme.png)

## Requirements

| Item | Version / note |
|---|---|
| Doorbell | Dahua (DHI-)VTO2311R-WP, tested firmware `4.810.0000000.3.R.20260528` |
| Home Assistant OS | **2026.11 or newer** (two-way talk needs 2026.11; the Dahua integration needs ≥ 2026.8) |
| Dahua integration | [rroller/dahua](https://github.com/rroller/dahua) **3.0.0 or newer** |
| Add-ons | VLC (bell sound), Asterisk (SIP server), Terminal & SSH or Samba share |
| HACS | for SIP Core (call popup/cards) |
| HTTPS | for the microphone in the Home Assistant app/browser |
| Speaker | 3.5 mm jack, USB or HDMI on the Raspberry Pi |

## Repository layout

```
├── docs/                      Step-by-step guides (read in order)
├── homeassistant/
│   ├── configuration_additions.yaml   → merge into /config/configuration.yaml
│   ├── packages/doorbell.yaml         → /config/packages/  (ring, Telegram, bell, cleanup)
│   ├── packages/doorbell_sip.yaml     → /config/packages/  (open-door script for the call screen)
│   ├── packages/doorbell_panel.yaml   → /config/packages/  (panel: Linphone to front + chime)
│   ├── dashboards/doorbell_card.yaml  → dashboard card (live view, open door, bell settings)
│   ├── dashboards/sip_cards.yaml      → SIP call card / call button
│   └── www/sip-config.json            → /config/www/  (SIP Core settings)
├── asterisk/
│   ├── addon_options.yaml             → Asterisk add-on configuration
│   ├── rtp.conf.EXAMPLE               → how to switch off STUN (local network only)
│   └── custom/                        → /addon_configs/b35499aa_asterisk/asterisk/custom/
├── linphone/                          Linphone provisioning files (phone 301, panel 302)
├── media/doorbell_sounds/             → /media/doorbell_sounds/  (5 bell MP3s)
└── tools/                             Scripts that generated the bell sounds
```

## Order of work

1. [Overview and how it fits together](docs/01-overview.md)
2. [Why the rroller Dahua integration](docs/02-choosing-integration.md)
3. [Install the Dahua integration without HACS](docs/03-install-dahua-integration.md)
4. [Entity names and the button test](docs/04-entities-and-button-test.md)
5. [Telegram, music bell and the Home Assistant package](docs/05-telegram-bell-package.md)
6. [SIP server: fix "not connected to server"](docs/06-sip-server.md)
7. [Receive the call on the SMT156 panel and phone (Linphone)](docs/07-calls-linphone.md)
8. [Talk to the guest in the Home Assistant app / tablet](docs/08-talk-in-home-assistant.md)
9. [Security hardening of the VTO2311R-WP](docs/09-security-hardening.md)
10. [Troubleshooting](docs/10-troubleshooting.md)
11. [Linphone: connect to the SIP server on the local network](docs/11-linphone.md)
12. [Calls only on the local network](docs/12-local-only-calls.md)
13. [SMT156 panel: chime_dingdong ringtone and Linphone on top](docs/13-panel-ringtone-popup.md)
14. [Sources](docs/sources.md)

## Placeholders you must change

Search the repository for `CHANGE_ME` and replace each with your own value:

| Placeholder | Where | What |
|---|---|---|
| `notify.telegram_bot_CHANGE_ME` | packages/doorbell.yaml | your Telegram chat entity |
| `CHANGE_ME_AMI_PASSWORD`, `CHANGE_ME_HA_USERS_SIP` | asterisk/addon_options.yaml, www/sip-config.json | add-on passwords |
| `CHANGE_ME_DOORBELL_SIP`, `CHANGE_ME_PHONE_SIP`, `CHANGE_ME_TABLET_SIP`, `CHANGE_ME_PHONE2_SIP` | asterisk/custom/pjsip_custom.conf | SIP passwords |
| `CHANGE_ME_your_ha_login_name` | www/sip-config.json | your Home Assistant login name |
| `PI_IP`, `CHANGE_ME_PHONE_SIP`, `CHANGE_ME_TABLET_SIP` | linphone/*.xml | Raspberry Pi IP and the SIP passwords |
| `CHANGE_ME_PANEL…`, `PI_IP` | packages/doorbell_panel.yaml | Fully Kiosk device ID and entities of the panel |

Make passwords with `openssl rand -base64 24`, one per device, never reused.

> ⚠️ **Do not commit your real passwords.** Keep this repository with placeholders, and keep
> your filled-in copies only on the Raspberry Pi (or in a private repo). See `.gitignore`.

## Entity names used

`camera.videodoorbell_main`, `binary_sensor.videodoorbell_button_pressed`
(the Dahua integration was added with the name **Videodoorbell**). Check yours in
*Developer tools → States* and replace them if they differ.

## Sounds

All five bell sounds were synthesized for this project with the scripts in `tools/`.
`bell_ragtime` uses the opening of *The Entertainer* (Scott Joplin, 1902) and
`chime_westminster` the Westminster quarters (1793); both melodies are public domain.
