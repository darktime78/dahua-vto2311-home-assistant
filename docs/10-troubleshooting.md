# 10. Troubleshooting

| Symptom | What to do |
|---|---|
| Doorbell says it cannot connect to the server | SIP server ([guide 6](06-sip-server.md)) |
| No `BackKeyLight` event on button press | SIP server missing or doorbell not registered — check the Asterisk log |
| "Dahua" not in Add integration | Ctrl+F5; `manifest.json` directly in `custom_components/dahua`; Settings → System → Logs (`dahua`) |
| Entities not found / automation does nothing | real entity names differ — [guide 4](04-entities-and-button-test.md) |
| No Telegram message | chat ID not allowed; wrong `notify.` entity; `/media` missing from `allowlist_external_dirs` |
| No video in Telegram | `stream` integration missing (part of `default_config`); camera slow — raise the delay |
| No bell sound | VLC add-on running? audio output selected? files in `/media/doorbell_sounds/`? |
| Several notifications per press | handled: the automation runs once per 20 s |
| Asterisk does not start after editing | syntax error in `pjsip_custom.conf` / `extensions.conf` — see add-on log; duplicate section names |
| Doorbell does not register (8001) | Server Type, IP, port 5060, password; firewall allowlist must include the Pi |
| Doorbell registers with another number than in `pjsip_custom.conf` | use the number the doorbell shows (Local Setting → Basic) everywhere: `pjsip_custom.conf`, `sip-config.json`, `sip_cards.yaml` |
| Log: `Could not create dialog to invalid URI '301'. Is endpoint registered and reachable?` | that device is not logged in — set up Linphone / the popup ([guide 7](07-calls-linphone.md)) |
| Log: `Everyone is busy/congested at this time (4:0/0/4)` | no device in the ring group was registered |
| Log: `172.30.32.2 failed to authenticate as 'admin'` | the Home Assistant **Asterisk integration** has a different AMI password than `ami_password` in the add-on — reconfigure it or remove it (not needed for calls) |
| Log: `Attempt 3 to send STUN request ... timed out` | Asterisk cannot reach a public STUN server; harmless for calls inside your home network |
| Call popup never opens | SIP Core installed + integration added? `ha_username` = login name? extension/password match the add-on? HTTPS? |
| Popup opens but no sound | microphone permission; doorbell audio G.711A 8 kHz |
| Popup "Open door" does nothing | `doorbell_sip.yaml` installed? try `"SERVICE_CALL"` |
| Talk button missing (Dahua) | HA 2026.11+, Dahua 3.0.0+, Labs → Two-way audio, HTTPS |
| Linphone / SMT156 panel does not ring | battery Unrestricted, keep-alive on, same Wi-Fi or VPN, number in the `Dial(...)` list — details in [guide 11](11-linphone.md) |
| Linphone connected but no / one-way audio | media encryption None, STUN/ICE off, SIP ALG off on the router ([guide 11](11-linphone.md)) |
| Echo | lower speaker volume or use earphones |
| Locked out of the doorbell web page | firewall allowlist without your PC IP — factory reset |
