# 7. Receive the call on phone and tablet (Linphone)

Guest presses the button → doorbell (8000) calls **200** → the Pi rings every device in
the ring group at once → the first to answer talks; the others stop. Offline devices are
skipped.

The accounts **301** (phone) and **302** (tablet) are already in
[`pjsip_custom.conf`](../asterisk/custom/pjsip_custom.conf); the ring group is in
[`extensions_doorbell_ADD_TO_END.conf`](../asterisk/custom/extensions_doorbell_ADD_TO_END.conf):

```ini
[default](+)
exten => 200,1,NoOp(Doorbell call from ${CALLERID(all)})
 same => n,Set(CALLERID(name)=Front door)
 same => n,Dial(PJSIP/100&PJSIP/101&PJSIP/301&PJSIP/302,40)
 same => n,Hangup()
```

Linphone uses 301/302 because Home Assistant users take the numbers from 100 upward.

## Linphone on Android

1. Linphone → **Use SIP account**:
   - Username **301** (tablet **302**)
   - Password: from `pjsip_custom.conf`
   - Domain: Raspberry Pi IP, e.g. `192.168.1.50`
   - Transport: **UDP**
2. Linphone settings → **Keep alive service** on.
3. Android → Settings → Apps → Linphone → Battery → **Unrestricted**.
4. Press the doorbell button: phone and tablet ring; answer and talk.

## Good to know

- **Outside home:** only through a VPN (Tailscale or WireGuard add-on).
  **Never forward port 5060** to the internet — SIP servers are attacked within hours.
- **Open the door:** Telegram button, dashboard, or the button in the SIP call popup.
- **Echo:** lower the speaker volume or use earphones.
- Telegram photos and the music bell keep working at the same time.
