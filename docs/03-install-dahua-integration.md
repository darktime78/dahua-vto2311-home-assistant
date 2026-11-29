# 3. Install the Dahua integration without HACS

First update Home Assistant to **2026.11 or newer**.

## Option A – Terminal & SSH add-on (no PC needed)

Settings → Add-ons → Add-on store → install **Terminal & SSH** → Start → Open Web UI:

```bash
mkdir -p /config/custom_components/dahua
cd /tmp
wget -O dahua.zip https://github.com/rroller/dahua/releases/latest/download/dahua.zip
unzip -o dahua.zip -d /config/custom_components/dahua
ls /config/custom_components/dahua
```

`manifest.json` and `__init__.py` must be **directly** in that folder. If there is an
extra folder inside, move its contents up:

```bash
mv /config/custom_components/dahua/dahua/* /config/custom_components/dahua/ \
  && rmdir /config/custom_components/dahua/dahua
```

Check versions, then restart:

```bash
grep '"version"' /config/custom_components/dahua/manifest.json   # 3.0.0 or newer
ha core info | grep version                                      # 2026.11 or newer
ha core restart
```

A correct install lists files such as `__init__.py`, `camera.py`, `binary_sensor.py`,
`vto.py`, `config_flow.py`, `manifest.json`, `services.yaml`, `translations/`.

## Option B – copy from a Linux PC with PCManFM (Samba share)

1. Home Assistant: install the **Samba share** add-on, set username + password in its
   Configuration, start it.
2. PC: install SMB support, then log out and back in:
   ```bash
   sudo apt install gvfs-backends gvfs-fuse   # Debian / Ubuntu / Raspberry Pi OS
   sudo pacman -S gvfs-smb                    # Arch / Manjaro
   sudo dnf install gvfs-smb                  # Fedora
   ```
3. PCManFM: **Ctrl+L** → `smb://homeassistant.local/config/` (or `smb://<Pi-IP>/config/`).
   Log in with the Samba user, domain `WORKGROUP`, tick *Remember forever*.
   Optional: Bookmarks → Add to Bookmarks.
4. Download **`dahua.zip`** from the latest rroller/dahua release (*Assets*, not
   *Source code*), extract it into a folder named `dahua`.
5. Copy it to `config/custom_components/dahua/` so `manifest.json` is directly inside.
6. Restart Home Assistant (Settings → System → Restart).

| Problem in PCManFM | Fix |
|---|---|
| "Operation not supported" / nothing happens | gvfs SMB package missing, or not logged out/in |
| Host not found | use the IP instead of `homeassistant.local` |
| Access denied / login loops | wrong Samba user/password; restart the add-on |
| Cannot create folders | open the `config` share itself, not the share list |

## After the restart

1. Press **Ctrl+F5** in the browser.
2. Settings → Devices & services → Add integration → **Dahua** → doorbell IP, username,
   password. Name used in this repository: **Videodoorbell**.
3. If "Dahua" is missing: check Settings → System → Logs for lines with `dahua`.

## Updating without HACS

Backup → repeat Option A or B → restart. Read the release notes first: entity names can
change between major versions.
