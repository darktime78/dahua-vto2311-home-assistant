# 2. Which Dahua integration, and why

**Chosen: [rroller/dahua](https://github.com/rroller/dahua)** (shown as *Dahua* in Home Assistant).

- One integration gives the **camera**, the **Button Pressed** sensor and the
  **open door** action, all set up from the UI (no YAML).
- Version **3.0.0** (November 2026) added **two-way talk** for doorbells on Home Assistant
  2026.11+, and it was tested by the contributor on a **DHI-VTO2311R-WP** — this exact model.
  Working audio setting on that unit: G.711A at 8 kHz.
- Actively maintained; requires Home Assistant 2026.8.0 or newer.

## Alternatives

| Integration | Good | Why not chosen |
|---|---|---|
| myhomeiot/DahuaVTO (HACS) | Lightweight, doorbell events, open door | YAML-only configuration, no camera entity, VTO2311 not in its device list. Useful as a **backup for events only**. |
| ONVIF (built in) | No HACS, gives video | No button sensor; ONVIF events on the VTO2311R-WP are reported as unreliable |
| Generic camera / RTSP | Simple | Video only — no button, no door opening |
| Amcrest (built in) | Official | Missing Dahua doorbell features |
| DahuaVTO2MQTT | Works | Separate Docker container + MQTT broker to maintain |

## Can be added later

- **Frigate** — person detection and continuous recording, alongside rroller (heavy on a
  Pi 4 without a Coral accelerator).
- **myhomeiot/DahuaVTO** — only if rroller misses button events; the ring automation
  already listens to the raw `dahua_event_received` event too.
