# 7. Receive the call on the SMT156 panel and the Android phone

Guest presses the button → doorbell (**8001**) calls **200** → the Pi rings every device in
the ring group at once → the first to answer talks; the others stop. Offline devices are
skipped automatically.

| Device | Number | App | Why |
|---|---|---|---|
| **SMT156 wall panel** (15.6" Android) | **302** (Linphone) or **101** (Home Assistant popup, [guide 8](08-talk-in-home-assistant.md)) | Linphone first, then the HA call popup | always on, on the wall |
| **Android phone** | **301** | Linphone | rings even when the phone is locked |
| Second phone (optional) | **303** | Linphone | same settings as 301 |
| Home Assistant users | 100, 101 … | SIP Core popup | auto-created by the add-on |

**Start with Linphone on both devices** — it is the quickest way to prove calls and audio
work. Add the Home Assistant popup on the panel afterwards.

The accounts **301**, **302** and **303** are in
[`pjsip_custom.conf`](../asterisk/custom/pjsip_custom.conf); the ring group is in
[`extensions_doorbell_ADD_TO_END.conf`](../asterisk/custom/extensions_doorbell_ADD_TO_END.conf):

```ini
[default](+)
exten => 200,1,NoOp(Doorbell call from ${CALLERID(all)})
 same => n,Set(CALLERID(name)=Front door)
 same => n,Dial(PJSIP/100&PJSIP/101&PJSIP/301&PJSIP/302&PJSIP/303,40)
 same => n,Hangup()
```

Linphone uses 301/302 because Home Assistant users take the numbers from 100 upward.

## Linphone setup (phone = 301, panel = 302)

Short version below. Full settings (codecs, video, STUN, battery, router) and ready-made
provisioning files: **[guide 11 – Linphone](11-linphone.md)**.

1. Install **Linphone** from the Play Store. If an older panel firmware does not offer it,
   use **Zoiper** with the same settings.
2. Linphone → **Use SIP account**:

   | Field | Phone | SMT156 panel |
   |---|---|---|
   | Username | `301` | `302` |
   | Password | value of `CHANGE_ME_PHONE_SIP` | value of `CHANGE_ME_TABLET_SIP` |
   | Domain | Raspberry Pi IP, e.g. `192.168.1.50` | same |
   | Transport | UDP | UDP |

3. Linphone settings → **Keep alive service** on.
4. Android → Settings → Apps → Linphone → Battery → **Unrestricted**; allow
   **microphone** and **camera**.
5. Check the Asterisk add-on log. Each device must appear like the doorbell does:
   ```
   == Endpoint 301 is now Reachable
   == Endpoint 302 is now Reachable
   ```
6. Press the doorbell button: phone and panel ring; answer and talk.

## Reading the Asterisk log

| Log line | Meaning |
|---|---|
| `Endpoint 8001 is now Reachable` | doorbell registered ✅ |
| `Executing [200@default:3] Dial(...)` | doorbell called the ring group ✅ |
| `Endpoint '301': Could not create dialog to invalid URI '301'. Is endpoint registered and reachable?` | the account exists but **no device is logged in** — set up Linphone / the popup |
| `Everyone is busy/congested at this time (4:0/0/4)` | none of the 4 devices answered because none was registered |

If a device never becomes *Reachable*: same Wi-Fi/network as the Pi, exact password from
`pjsip_custom.conf`, Asterisk add-on restarted after editing.

## Good to know

- **Outside home:** only through a VPN (Tailscale or WireGuard add-on).
  **Never forward port 5060** to the internet — SIP servers are attacked within hours.
- **Open the door:** Telegram button, dashboard, or the button in the SIP call popup.
- **Echo:** lower the speaker volume or use earphones.
- Telegram photos and the music bell keep working at the same time.
