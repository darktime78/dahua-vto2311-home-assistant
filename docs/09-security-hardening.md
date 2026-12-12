# 9. Security hardening of the VTO2311R-WP

Firmware checked: `4.810.0000000.3.R.20260528`. Menu paths are from the VTO2311R-WP user
manual and may be named slightly differently on your firmware.
**After each step, check that Home Assistant still shows the picture and gets the button press.**

## Two accounts: admin + Home Assistant

The manual describes the admin account and **ONVIF users** (for other devices to watch
the video over ONVIF), but no general user/group management. Also, Home Assistant needs
**control** rights (events, open door, cancel call, talk) — a pure viewer is not enough.

| Your firmware shows… | Do this |
|---|---|
| **System → Account** with groups | Create group `haos` with only live view, talk, unlock, events/alarms (no configuration, maintenance, upgrade, user management). Create user `haos` in it and use it in the Dahua integration. Test every feature. |
| Only **admin + ONVIF User** (most likely) | `admin` is yours, from your PC. Home Assistant also uses admin, and the **firewall allowlist** (step 2) limits logins to your PC and the Pi. Create an ONVIF user only for a video-only system (e.g. Frigate). |

## Step by step

### 1. Passwords and lockout
- Admin password: 16+ characters, unique, in a password manager.
- **Security Management → Attack Defense → Account Lockout**: 5 attempts, 30 minutes.

### 2. Firewall allowlist (most important)
- **Security Management → Attack Defense → Firewall** → **Allowlist** mode.
- Add only the **Raspberry Pi IP** and your **PC IP** (both fixed in the router).
- Add the Pi first and save, then the PC — a mistake can lock you out (factory reset).

### 3. Services – Network Settings → Basic Services

| Service | Setting | Why |
|---|---|---|
| SSH | **Off** | not needed |
| **CGI** | **Keep ON** | the manual suggests off, but the Dahua integration uses this HTTP/CGI API; the firewall protects it |
| ONVIF | Off unless you created an ONVIF user | |
| Auto Registration, LLDP | Off | |
| UPnP, SNMP, SMTP, multicast/search (if present) | Off | Dahua recommends disabling unneeded services |

### 4. HTTPS
**Security Management → System Service** → select a device certificate → enable HTTPS, and
use `https://` from your PC. If the Dahua integration stops connecting, switch it back off
(the firewall already limits access).

### 5. Authentication and Anti-DoS
- **Security Management → Security Authentication**: strongest digest algorithm. If Home
  Assistant cannot log in afterwards, step back one level.
- Turn on **Anti-DoS** (SYN/ICMP flood) and **Security Warning**.

### 6. Cloud / P2P
- Using Asterisk + Linphone / Home Assistant only → **P2P off** (and Mobile Push). No
  connection to Dahua's cloud.
- Want the DMSS app → P2P must stay on.

### 7. Router
- **Block internet** for the doorbell's IP (if P2P is off), or use a separate IoT
  network/VLAN.
- **Forward no ports** to the doorbell, and none for SIP (5060, 8089). VPN for remote access.

### 8. Firmware and logs
- Check Dahua's support site and security advisories every few months.
- NTP for correct log times; review logs for failed logins.

### 9. Physical security
If the lock is wired straight to the doorbell's relay, someone could open the outdoor case
and short the wires. Safer: lock relay/controller **inside** the house; enable tamper
alarms if available.

## Calls only on the home network

See [guide 12](12-local-only-calls.md): LAN-only SIP accounts, no STUN/TURN, Linphone on
Wi-Fi only, no port forwarding.

## Home Assistant side

- Strong, unique SIP passwords (no `CHANGE_ME...` left).
- `/config/www/` is served at `/local/` **without login**, so `sip-config.json` is not
  secret: keep SIP ports closed so its passwords only work inside your home.
- Telegram: only your own chat IDs allowed.
- Encrypt Home Assistant backups (they contain the doorbell password).
- Do not push filled-in configs to a public repository.
