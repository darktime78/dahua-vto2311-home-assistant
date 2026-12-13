# 11. Linphone: connect to the SIP server on Home Assistant (local network)

Linphone on the **Android phone (301)** and the **SMT156 panel (302)** registers to the
Asterisk add-on on the Raspberry Pi. When the doorbell (8001) calls ring group 200, both
ring like a normal phone call — even when the phone is locked.

Everything stays on your home network. No Linphone account, no Linphone cloud.

## What you need

| Item | Value |
|---|---|
| Raspberry Pi IP | fixed in your router, e.g. `192.168.1.50` (`PI_IP` below) |
| SIP port | `5060`, UDP |
| Phone account | `301` / password `CHANGE_ME_PHONE_SIP` from `pjsip_custom.conf` |
| Panel account | `302` / password `CHANGE_ME_TABLET_SIP` from `pjsip_custom.conf` |
| Second phone (optional) | `303` / password `CHANGE_ME_PHONE2_SIP` |
| Network | phone/panel on the **same Wi-Fi/LAN** as the Pi (or via VPN) |

The accounts 301 and 302 are already defined in
[`asterisk/custom/pjsip_custom.conf`](../asterisk/custom/pjsip_custom.conf) with
`rtp_symmetric`, `force_rport` and `rewrite_contact` for phones on Wi-Fi.

---

## Method A – manual setup (recommended)

Menu names differ slightly between Linphone versions; the values are what matters.

### 1. Add the account

1. Install **Linphone** from the Play Store (no account needed). On panels where it is not
   offered, use **Zoiper** with the same values.
2. Start screen → **Use SIP account** (sometimes *Use a third-party SIP account*).
3. Fill in:

   | Field | Phone | SMT156 panel |
   |---|---|---|
   | Username | `301` | `302` |
   | Password | phone password | panel password |
   | Domain | `PI_IP` (e.g. `192.168.1.50`) | `PI_IP` |
   | Display name | `Phone` | `SMT156 panel` |
   | Transport | **UDP** | **UDP** |

4. Log in. The account status must turn **green / Connected**.

### 2. Account settings

Open the account (tap its name → settings):

| Setting | Value | Why |
|---|---|---|
| SIP proxy / server URI | `<sip:PI_IP:5060;transport=udp>` | the Asterisk add-on |
| Outbound proxy | **on** | route all calls through the Pi |
| Registration expiry | `120` s | quick re-registration after Wi-Fi changes or sleep |
| Push notifications | **off** | Linphone push only works with Linphone's own servers, not with your local Asterisk |
| AVPF | off | not needed |

### 3. App settings

| Menu | Setting | Value |
|---|---|---|
| Network | STUN / ICE / TURN | **off** — local network only; STUN to the internet also fails (seen in the Asterisk log) |
| Network | Allow IPv6 | off |
| Calls | Media encryption | **None** (Asterisk endpoints use plain RTP) |
| Calls | Auto-answer | off |
| Audio | Codecs | **PCMA (G.711A)** on and first, PCMU on, Opus on |
| Video | Enable video | on |
| Video | Automatically accept video | **on** — you see the guest when you answer |
| Video | Codecs | **H264** on (the doorbell sends H.264), VP8 on |
| Advanced | Keep alive service / run in background | **on** |
| Advanced | Start at boot | **on** |
| Advanced | Device ringtone | your choice |

### 4. Android settings (important — otherwise the call is missed)

- Settings → Apps → Linphone → **Battery → Unrestricted** (no battery optimization).
- Settings → Apps → Linphone → **Mobile data → off** (Wi-Fi only; calls are local-only, see [guide 12](12-local-only-calls.md)).
- Permissions: **Microphone, Camera, Notifications, Phone** → allow.
- Allow **Display over other apps / full-screen notifications** so the call screen opens.
- Some brands (Xiaomi, Huawei, Samsung): allow **Autostart** and lock Linphone in the
  recent-apps list.
- **SMT156 panel:** keep it on mains power, disable sleep/deep sleep for Wi-Fi, and set
  Linphone to start at boot.

---

> **Panel:** ding-dong ringtone and Linphone on top of the dashboard → [guide 13](13-panel-ringtone-popup.md).

## Method B – provisioning file (fills everything in automatically)

Ready-made files: [`linphone/linphone-phone-301.xml`](../linphone/linphone-phone-301.xml)
and [`linphone/linphone-panel-302.xml`](../linphone/linphone-panel-302.xml).
They set the account, UDP transport, no STUN, no encryption, G.711A + H.264 first, and are
applied once.

1. Edit the file: replace every `PI_IP` and the `CHANGE_ME_..._SIP` password.
2. Copy it to `/config/www/linphone/` on Home Assistant (Samba share or File editor).
3. In Linphone: **Assistant → Fetch remote configuration** (or Settings → Advanced →
   *Remote provisioning*) and enter:
   ```
   http://PI_IP:8123/local/linphone/linphone-phone-301.xml
   ```
   (panel: `linphone-panel-302.xml`). Linphone restarts and loads the account.
   You can also turn this URL into a QR code with any QR generator and scan it in Linphone.
4. **Delete the file from `/config/www/linphone/` right after import** — files under
   `/local/` can be read without logging in.
5. Still do the Android settings from Method A, step 4.

If Linphone ignores some values, finish with Method A — the provisioning keys can vary
between Linphone versions.

---

## Check that it works

1. Linphone shows the account as **Connected** (green).
2. Asterisk add-on → Log:
   ```
   == Endpoint 301 is now Reachable
   == Endpoint 302 is now Reachable
   ```
3. Press the doorbell button → phone and panel ring → answer → you hear and see the guest.
4. Optional test without the doorbell: on the phone dial **302** — the panel should ring
   (the add-on's default dialplan connects extensions directly).

## Router / network tips

- **Disable "SIP ALG"** on the router if it has it — it often breaks registration and audio.
- **Wi-Fi client isolation / guest network:** must be off for the phone and panel, or
  they cannot reach the Pi.
- Phone and Pi on the same subnet (e.g. both `192.168.1.x`).
- **From outside the home:** connect the phone with the **Tailscale or WireGuard** add-on
  VPN and keep `PI_IP` as the domain (or the Pi's VPN IP). **Never forward port 5060.**

## Troubleshooting Linphone

| Symptom | Fix |
|---|---|
| Account stays red / "Registration failed" | wrong password or username; domain must be the Pi IP; transport UDP; Asterisk add-on restarted after editing `pjsip_custom.conf` |
| Log: `Could not create dialog ... Is endpoint registered and reachable?` | Linphone not connected at that moment — battery optimization, Wi-Fi sleep, or the app was closed |
| Registered, but phone does not ring when locked | Battery Unrestricted, Keep alive on, full-screen notifications allowed, Autostart (brand-specific) |
| Call connects but no audio | Media encryption None; STUN/ICE off; SIP ALG off on the router |
| Audio one way only | `rtp_symmetric`/`force_rport`/`rewrite_contact` present in `pjsip_custom.conf` (they are); SIP ALG off |
| No video | Video enabled, *Automatically accept video* on, H264 enabled |
| Works at home, not outside | expected without VPN — use Tailscale / WireGuard |
