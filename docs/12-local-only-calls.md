# 12. Calls only on the local network

Goal: the doorbell, the SMT156 wall panel and the mobile phones call each other **only
inside the home network**. Nothing from the internet can register, call or listen, and
the SIP server never contacts anything outside.

| Layer | What makes it local-only |
|---|---|
| Asterisk (SIP server) | accounts accept only `192.168.1.0/24`; no STUN/TURN |
| Doorbell | calls only the Pi; cloud/P2P off; internet blocked in the router |
| Linphone | server = the Pi's **private** IP; STUN/ICE/push off; Wi-Fi only |
| Router | no port forwarding; SIP ALG off |
| Home Assistant popup | reached only through Home Assistant on the LAN |

Telegram is the only part that uses the internet — so when you are away you still get the
photo and video, but no call.

---

## 1. Asterisk: accept only the home network

[`asterisk/custom/pjsip_custom.conf`](../asterisk/custom/pjsip_custom.conf) uses one shared
template for all accounts (doorbell 8001, phone 301, panel 302, second phone 303):

```ini
[lan-endpoint](!)
type=endpoint
...
deny=0.0.0.0/0.0.0.0
permit=192.168.1.0/255.255.255.0            ; <-- LAN
contact_deny=0.0.0.0/0.0.0.0
contact_permit=192.168.1.0/255.255.255.0    ; <-- LAN
```

- `deny` / `permit` — SIP requests are accepted only from home-network addresses.
- `contact_deny` / `contact_permit` — a device can only register an address inside the
  home network.
- If your network is not `192.168.1.x`, change the two `<-- LAN` lines once.
- A VPN (Tailscale `100.x`, WireGuard) is **also blocked** by this on purpose.

Copy the file to `/addon_configs/b35499aa_asterisk/asterisk/custom/` and restart the
Asterisk add-on.

## 2. Asterisk: no STUN / TURN (also fixes the 18-second call delay)

By default Asterisk asks a public STUN server (Google, `74.125.250.129`) before each call.
If it cannot be reached, **every call is delayed ~18 s** and the doorbell gives up before
the phone rings — the phone then only shows a missed call.

1. Terminal & SSH add-on — find the STUN lines:
   ```bash
   grep -rn -i "stun\|turn" /addon_configs/b35499aa_asterisk/asterisk/default/
   ```
2. Copy the file that contains them (normally `rtp.conf`) to `custom`:
   ```bash
   cp /addon_configs/b35499aa_asterisk/asterisk/default/rtp.conf \
      /addon_configs/b35499aa_asterisk/asterisk/custom/rtp.conf
   ```
3. In `custom/rtp.conf` put `;` in front of every `stunaddr=` and `turnaddr=` line.
   Keep `icesupport=yes` (the Home Assistant popup needs ICE, with local addresses only).
   A minimal example is in [`asterisk/rtp.conf.EXAMPLE`](../asterisk/rtp.conf.EXAMPLE).
4. Restart the add-on. The log must have **no more** `STUN request ... timed out` lines,
   and `Called PJSIP/301` must appear in the **same second** as `Dial(...)`.

## 3. Doorbell (VTO2311R-WP)

| Setting | Value |
|---|---|
| Network → SIP Server → Server IP | the Pi (local IP) |
| P2P / cloud (Easy4ip/DMSS) | **Off** |
| Mobile push | **Off** |
| Firewall → Allowlist | the Pi + your admin PC only ([guide 9](09-security-hardening.md)) |
| Ring / call time | **60 s**, so the phones have time to answer |
| Router | block internet access for the doorbell's IP |

## 4. Linphone on the phones and the panel

Full setup: [guide 11](11-linphone.md). For local-only:

| Setting | Value |
|---|---|
| Domain / proxy | the Pi's **private** IP, e.g. `192.168.1.50` — unreachable from mobile data |
| Transport | UDP |
| STUN / ICE / TURN | **off** |
| Push notifications | **off** |
| Media encryption | None |
| Android → Apps → Linphone → Mobile data | **off** (Wi-Fi only) |
| Android → Apps → Linphone → Battery | **Unrestricted** |
| Linphone → Keep alive service | **on** |
| Account expiry | **120 s** |

When the phone leaves home it simply shows as *Unreachable* in the Asterisk log — that is
expected. Back on the home Wi-Fi it registers again within ~2 minutes.

**Second phone:** account **303** is ready in `pjsip_custom.conf` and in the ring group —
set it up the same way (username 303, password `CHANGE_ME_PHONE2_SIP`).

## 5. Router

- **No port forwarding** to the Pi for SIP/RTP: 5060, 5038, 8088, 8089, 10000–20000.
- **SIP ALG off** (breaks local SIP too).
- **Wi-Fi client isolation off** for the network the phones and panel use.
- Doorbell, Pi, panel and phones on the **same subnet** (`192.168.1.x`).

## 6. Home Assistant call popup on the panel (optional)

The Home Assistant users (100, 101) connect through Home Assistant itself, after logging
in. They stay local as long as Home Assistant is not reachable from the internet (no
remote access, no port 8123 forwarded). Because the popup needs HTTPS for the microphone,
the simplest local-only choice for the wall panel is **Linphone (302)**.

## 7. Calls between the devices (intercom)

The add-on's default dialplan connects extensions directly:

| From | Dial | Rings |
|---|---|---|
| Phone | `302` | the wall panel |
| Panel | `301` | the phone |
| Phone / panel | `303` | the second phone |
| Phone / panel | `8001` | the doorbell (to look outside — depends on the doorbell firmware) |

## 8. Test checklist

1. Phone on **home Wi-Fi** → Linphone account green, log: `Endpoint 301 is now Reachable`.
2. Phone on **mobile data** (Wi-Fi off) → account cannot register (expected).
3. Doorbell button → phone and panel ring within 1–2 seconds; no STUN lines in the log.
4. Phone locked for 5 minutes → no `Endpoint 301 is now Unreachable` while at home.
5. Phone dials `302` → the panel rings.
