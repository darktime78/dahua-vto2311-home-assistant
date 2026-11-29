# 4. Entity names and the button test

## Entity names

The configs use these names (integration added as **Videodoorbell**):

```
camera.videodoorbell_main
binary_sensor.videodoorbell_button_pressed
```

Check them in **Developer tools → States** (filter `videodoorbell`). If yours differ,
replace them in:

- `homeassistant/packages/doorbell.yaml`
- `homeassistant/packages/doorbell_sip.yaml`
- `homeassistant/dashboards/*.yaml`
- `homeassistant/www/sip-config.json`

## Does the button press reach Home Assistant?

1. Developer tools → **Events** → *Listen to events*: `dahua_event_received` → Start listening.
2. Press the doorbell button.
3. Expected: `"Code": "BackKeyLight"` with `"State": 1` or `2`, and
   `binary_sensor.videodoorbell_button_pressed` turns **on**.

## If nothing arrives

Without an indoor monitor (VTH) or another SIP extension to call, the doorbell often does
not report the button press at all (known issue
[rroller/dahua #359](https://github.com/rroller/dahua/issues/359)). The same cause makes the
doorbell announce that it cannot connect to the server. Fix: set up the SIP server
([guide 6](06-sip-server.md)), then repeat this test.
