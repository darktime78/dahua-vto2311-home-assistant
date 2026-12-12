# 8. Talk to the guest in the Home Assistant app or on a tablet

There are three ways. They can be combined.

## Way 1 – SIP Core call popup (rings inside Home Assistant) ✅ recommended for the tablet

Requires: Asterisk add-on ([guide 6](06-sip-server.md)), **HTTPS** for Home Assistant, HACS.

1. HACS → ⋮ → Custom repositories →
   `https://github.com/TECH7Fox/sipcore-hass-integration`, category **Integration** →
   install **SIP Core** → restart Home Assistant.
2. Settings → Devices & services → Add integration → **SIP Core**.
3. Copy [`homeassistant/www/sip-config.json`](../homeassistant/www/sip-config.json) to
   `/config/www/sip-config.json` and set:
   - `ha_username` = the **login name** of each Home Assistant user (not the display name)
   - `extension` = that user's number from `sip_default.conf`
   - `password` = the add-on's `auto_add_secret`
4. Copy [`homeassistant/packages/doorbell_sip.yaml`](../homeassistant/packages/doorbell_sip.yaml)
   to `/config/packages/` (provides `script.doorbell_open_door`) and restart.
5. Add the call card from
   [`homeassistant/dashboards/sip_cards.yaml`](../homeassistant/dashboards/sip_cards.yaml).
6. Allow the **microphone** for the Home Assistant app / tablet browser.

### On the SMT156 wall panel

1. Log in to Home Assistant on the panel as its own user, e.g. **tablet**, and make it a
   **person** so the add-on creates an extension for it (check `sip_default.conf`).
2. Put that user in `sip-config.json` (`ha_username`, `extension`, `auto_add_secret`).
3. The doorbell's number in `sip-config.json` and `sip_cards.yaml` must match the number it
   registers with in the Asterisk log — **8001** here. With a wrong number the popup shows
   no camera and no name.
4. Keep the dashboard always open with **Fully Kiosk Browser**, over **HTTPS**.
5. On Android 8–10 panels, update **Android System WebView** from the Play Store; the popup
   needs a recent WebView for calls.
6. When the popup works, Linphone's 302 on the panel can be removed — the ring group
   already calls the panel's Home Assistant extension.

SIP Core connects to the Asterisk add-on through Home Assistant ingress by default, so no
extra ports or SSL on the SIP server are needed. Home Assistant itself still needs HTTPS
(Nabu Casa, or DuckDNS + Let's Encrypt) because browsers only allow the microphone on
secure pages.

On an incoming call the popup opens automatically (large mode), shows the doorbell camera
and an **Open door** button. If that button does nothing, change `"service_call"` to
`"SERVICE_CALL"` in `sip-config.json` and in the card.

**Limitation:** the popup rings only while the Home Assistant app/dashboard is open.
Best fit: a **wall tablet** with the dashboard always open (Fully Kiosk Browser). For the
phone in your pocket, add Linphone ([guide 7](07-calls-linphone.md)) and/or the phone
notification from `doorbell.yaml`.

## Way 2 – two-way talk from the Dahua integration (no ringing)

1. Home Assistant **2026.11+**, Dahua integration **3.0.0+**.
2. Settings → System → Labs → turn on **Two-way audio**.
3. Dahua integration → Configure: keep *Don't open the two-way audio channel when
   streaming* **off**.
4. Doorbell web page: main stream audio **G.711A, 8000 Hz** (PCM/L16 16 kHz gave no sound
   in the test).
5. Open Home Assistant over **HTTPS**; allow the microphone.

Open the doorbell camera → talk button. Limits: no echo cancellation on this doorbell;
tested on one VTO2311R-WP only; no ringing. If talk fails while the doorbell is still
calling, run the Dahua "cancel call" action (Developer tools → Actions) first.

## Way 3 – Dahua DMSS app

Official app: real incoming video call, talk, door opening, no HTTPS setup — but it goes
through Dahua's cloud and needs P2P enabled on the doorbell (see
[guide 9](09-security-hardening.md)).
