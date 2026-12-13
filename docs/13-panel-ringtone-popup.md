# 13. SMT156 panel: chime_dingdong ringtone and Linphone on top

Two goals for the wall panel when the doorbell rings:

1. it plays **`chime_dingdong.mp3`** instead of the standard ringtone;
2. the **Linphone call window pops up above all other windows** (also above the Fully
   Kiosk dashboard).

Each has two layers: settings on the panel itself (work without Home Assistant), and a
Home Assistant automation through Fully Kiosk (most reliable). Use both.

---

## Part A – settings on the panel

### A1. chime_dingdong as the Linphone ringtone

Linphone on Android plays the **system / notification-channel ringtone**, so set the file
there.

1. Put `chime_dingdong.mp3` on the panel in the folder **`Ringtones`**
   (internal storage). Ways:
   - USB stick or cable from the PC, or
   - temporarily copy it to `/config/www/doorbell_sounds/` and open
     `http://PI_IP:8123/local/doorbell_sounds/chime_dingdong.mp3` in the panel browser →
     download → move to `Ringtones` with the file manager.
2. Set it as ringtone (one of these exists, depending on Android version):
   - Android **Settings → Sound → Phone ringtone → chime_dingdong**, and/or
   - **Settings → Apps → Linphone → Notifications →** the channel for **incoming calls**
     → **Sound → chime_dingdong**.
3. Ring volume to maximum, Do Not Disturb off.
4. Test: from the phone dial **302** → the panel rings with the ding-dong (it repeats
   while ringing).

If the Linphone version on the panel ignores the system ringtone, use part B2 (Home
Assistant plays the chime on the panel) and set the Linphone ringtone to silent to avoid
two sounds.

### A2. Linphone above other windows

| Setting on the panel | Value |
|---|---|
| Settings → Apps → Linphone → **Display over other apps** | **allow** |
| Settings → Apps → Special app access → **Full-screen notifications / full-screen intents** → Linphone | **allow** (without it Linphone 6 shows a warning and the call screen may not open when the screen is off) |
| Settings → Apps → Linphone → Notifications → incoming calls channel | **Urgent / Pop on screen**, show on lock screen |
| Settings → Apps → Linphone → Battery | **Unrestricted** |
| Do Not Disturb | off |

**Fully Kiosk Browser** (if the dashboard runs in it):

- *Kiosk Mode* on → **App whitelist**: add `org.linphone`, so Linphone may come to the
  front while kiosk mode is locked.
- Turn off options that force Fully back to the front immediately (names vary by
  version, e.g. "bring to foreground" / "force foreground" / "on inactivity").
- Optional: *Web Browser Settings* → turn off "Load start URL on Home button", so the Home
  button does not interrupt a call.

---

## Part B – Home Assistant automation through Fully Kiosk (most reliable)

File: [`homeassistant/packages/doorbell_panel.yaml`](../homeassistant/packages/doorbell_panel.yaml)

When the doorbell button is pressed:

1. `fully_kiosk.start_application` with `org.linphone` → **Linphone comes to the front**
   on the panel (above the dashboard);
2. if the switch *Panel: play chime_dingdong* is on → **chime_dingdong plays on the panel**
   through the Fully Kiosk media player;
3. after *Panel: back to dashboard after* (default 120 s) → if Linphone is still in front,
   **the dashboard comes back** (`Bring to foreground` button of Fully Kiosk).

### B1. Connect Fully Kiosk to Home Assistant

1. Fully Kiosk on the panel → Settings → **Remote Administration** → on, set a password
   (Remote Administration is a Fully Kiosk PLUS feature).
2. Home Assistant → Settings → Devices & services → Add integration →
   **Fully Kiosk Browser** → panel IP + the Remote Admin password.
3. Open the new device and note:
   - the **device ID** (in the browser address bar of the device page, the long code
     after `/device/`)
   - the **media player** entity (`media_player.…`)
   - the **Current foreground app** sensor (`sensor.…_foreground_app` or similar)
   - the **Bring to foreground** button (`button.…_bring_to_foreground` or similar)

### B2. Install the package

1. Replace in `doorbell_panel.yaml`:

   | Placeholder | Value |
   |---|---|
   | `CHANGE_ME_PANEL_DEVICE_ID` | device ID from B1 |
   | `media_player.CHANGE_ME_PANEL` | the panel media player |
   | `sensor.CHANGE_ME_PANEL_foreground_app` | foreground app sensor |
   | `button.CHANGE_ME_PANEL_bring_to_foreground` | bring to foreground button |
   | `PI_IP` | Raspberry Pi IP |

2. Copy `media/doorbell_sounds/chime_dingdong.mp3` to `/config/www/doorbell_sounds/`
   (the panel downloads it from `http://PI_IP:8123/local/doorbell_sounds/`).
3. Copy `doorbell_panel.yaml` to `/config/packages/` and restart Home Assistant.
4. Dashboard: add the switch **Panel: play chime_dingdong** and the number
   **Panel: back to dashboard after** to a card.

### B3. Which chime should play?

| Setup | Result |
|---|---|
| Linphone ringtone = chime_dingdong (A1), switch **off** | Linphone rings with ding-dong, repeating until answered — **recommended** |
| Linphone ringtone silent, switch **on** | Home Assistant plays ding-dong once per ring through Fully Kiosk |
| both on | two sounds at once — avoid |

### B4. Test

1. Press the doorbell button with the dashboard open on the panel.
2. Within 1–2 s Linphone appears on top with the incoming call and the ding-dong plays.
3. Answer, talk, hang up.
4. After the set time the dashboard returns by itself.

## Troubleshooting

| Problem | Fix |
|---|---|
| Linphone rings but stays behind the dashboard | part A2 permissions; Fully whitelist `org.linphone`; part B automation |
| `fully_kiosk.start_application` does nothing | Remote Administration on; correct device ID; Fully Kiosk integration online |
| Standard ringtone instead of ding-dong | file in `Ringtones`; set it in the Linphone notification channel too; or use B2 with Linphone silent |
| No chime from Home Assistant | file in `/config/www/doorbell_sounds/`; URL opens in the panel browser; media player entity correct |
| Dashboard comes back during a long call | raise *Panel: back to dashboard after* |
