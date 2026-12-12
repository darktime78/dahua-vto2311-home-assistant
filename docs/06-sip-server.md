# 6. SIP server: fix "not connected to server"

**Why:** on a call-button press the doorbell tries to call an indoor monitor (usually room
9901) through a **SIP server**. With no indoor monitor and no server it announces that it
cannot connect. The same cause often stops the button event reaching Home Assistant.

## Option A (quick) – the doorbell is its own SIP server

1. Doorbell web page → **Network → SIP Server**: enable **SIP Server**, Server Type **VTO**,
   IP = the doorbell's own IP, port 5060, domain VDP. Save (it reboots).
2. Household / room management: add room **9901**.
3. Local Setting → Basic: number to call **9901**.

The message stops; nobody answers the call, but the button event usually arrives.

## Option B (recommended) – Asterisk on the Raspberry Pi

### 1. Install the add-on

1. Settings → Add-ons → Add-on store → ⋮ → Repositories →
   `https://github.com/TECH7Fox/asterisk-hass-addons` → install **Asterisk**.
2. Paste [`asterisk/addon_options.yaml`](../asterisk/addon_options.yaml) into its
   Configuration (Edit in YAML) and set your passwords.
3. Start once, then stop. This creates
   `/addon_configs/b35499aa_asterisk/asterisk/default/` and `.../custom/`.
4. Open `default/sip_default.conf` and note each Home Assistant person's extension
   (auto-generated, starting at **100**).

### 2. Asterisk files

| Number | Device |
|---|---|
| 100, 101 … | Home Assistant users (auto) |
| 8001 | the doorbell |
| 301, 302, 303 | Linphone on phone / SMT156 panel / second phone |
| 200 | ring group the doorbell calls |

1. Copy [`asterisk/custom/pjsip_custom.conf`](../asterisk/custom/pjsip_custom.conf) to
   `/addon_configs/b35499aa_asterisk/asterisk/custom/` and replace every `CHANGE_ME_...`.
2. Copy `default/extensions.conf` to `custom/extensions.conf`, then paste the block from
   [`extensions_doorbell_ADD_TO_END.conf`](../asterisk/custom/extensions_doorbell_ADD_TO_END.conf)
   at the end. `[default](+)` appends to the add-on's own dialplan instead of replacing it.
   Edit the `Dial(...)` list to your numbers.
3. Start the add-on and read its **Log**.

> Files at the root of `custom/` replace the default file of the same name — that is why
> `extensions.conf` is copied from `default/` first.

### 3. Doorbell web page

**Network → SIP Server**

| Field | Value |
|---|---|
| SIP Server (enable) | **Off** (the Pi is the server) |
| Server Type | **DSS Express / DSS Pro** |
| Server IP | Raspberry Pi IP |
| Port | 5060 |
| Username / Password | 8001 / `CHANGE_ME_DOORBELL_SIP` |
| Domain | VDP (default) |
| Other fields | empty |

**Local Setting → Basic**: doorbell number **8001**, number to call **200**.
Main stream audio: **G.711A, 8000 Hz**.

### 4. Check

- Asterisk log: the doorbell (8001) registers.
- Press the button: no "server" message.
- Repeat the button test from [guide 4](04-entities-and-button-test.md): `BackKeyLight` appears.

> Fixed IPs for the doorbell and the Pi are required — if an IP changes, the doorbell
> loses the server.
