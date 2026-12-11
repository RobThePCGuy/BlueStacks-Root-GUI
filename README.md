# BlueStacks Root GUI

[![GitHub Repo Stars](https://img.shields.io/github/stars/RobThePCGuy/BlueStacks-Root-GUI?style=social)](https://github.com/RobThePCGuy/BlueStacks-Root-GUI)
[![YouTube Video Views](https://img.shields.io/youtube/views/zpihBs3FtEc?style=social)](https://youtu.be/zpihBs3FtEc)
[![Latest Release](https://img.shields.io/github/v/release/RobThePCGuy/BlueStacks-Root-GUI)](https://github.com/RobThePCGuy/BlueStacks-Root-GUI/releases/latest)
[![Last Updated](https://img.shields.io/github/last-commit/RobThePCGuy/BlueStacks-Root-GUI)](https://github.com/RobThePCGuy/BlueStacks-Root-GUI/commits/master)

**Root BlueStacks 5 from a simple window.** No command line, no downgrading, no hunting for an old version. Patch the engine once, tick an instance, click **Native Root**, start BlueStacks. Want Magisk with modules instead? Click **Manager Root** and the tool installs Kyubi (an emulator build of Magisk), its app, and one-click ReZygisk and LSPosed.

<p align="center">
  <img src="docs/screenshots/instances-native-root.png" width="640" alt="The Instances page: two instances listed, Tiramisu64 ticked and showing Native root, with Launch, Restart, Toggle R/W, Disable Native Root and Manager Root buttons" />
</p>

- **Windows:** BlueStacks 5, including the **latest 5.22 builds**. Normal, China and MSI editions.
- **Mac:** BlueStacks Air on **Apple Silicon**. (The Intel Mac build is not supported; the tool detects it and leaves it alone.)
- **Everything is reversible.** Every change keeps a backup and has an undo button.

> [!TIP]
> **The latest BlueStacks roots. You do not need to downgrade.** BlueStacks 5.22 added a security check that shuts rooted instances down with *"Android system doesn't meet security requirements."* This tool patches that check out. Verified on 5.22.232.1002 (Android 7, 9, 11 and 13). If someone told you to downgrade to 5.21, you don't have to anymore.

---

## Contents

- [Quick Start (Windows)](#quick-start-windows)
- [Which Root Should I Pick?](#which-root-should-i-pick)
- [Magisk, Modules, ReZygisk and LSPosed](#magisk-modules-rezygisk-and-lsposed)
- [Guide to Every Page](#guide-to-every-page)
- [Installation](#installation)
- [Rooting BlueStacks Air (Mac)](#rooting-bluestacks-air-mac)
- [Keep Root After BlueStacks Updates](#keep-root-after-bluestacks-updates)
- [Troubleshooting](#troubleshooting)
- [Version Compatibility](#version-compatibility)
- [How It Works](#how-it-works)
- [Development](#development)
- [Contributing](#contributing)
- [Credits](#credits)
- [License](#license)

---

## Quick Start (Windows)

You don't need to know which BlueStacks version you have. The tool detects it and only shows the buttons that apply.

**1. Open BlueStacks once, then close it.** Let your instance finish booting the first time. The tool can only root an instance that already exists.

**2. Download and run the tool.** Grab `BlueStacksRootGUI.exe` from **[Releases](https://github.com/RobThePCGuy/BlueStacks-Root-GUI/releases/latest)**, right-click it, and choose **Run as administrator**. It opens on the Dashboard and finds BlueStacks on its own.

**3. Patch the engine (once per install).** Click the red **Patch BlueStacks Engine (required for root)** button and confirm. BlueStacks is closed for you, and the original files are backed up.

<p align="center">
  <img src="docs/screenshots/dashboard-unpatched.png" width="420" alt="Dashboard before patching: the install is found and a red Patch BlueStacks Engine button is shown" />
  &nbsp;
  <img src="docs/screenshots/dashboard-patched.png" width="420" alt="Dashboard after patching: the button now reads Engine patched (click to Undo) in green" />
</p>

When it's done, the button turns green and reads **Engine patched (click to Undo)**.

> Don't see the red button at all? You're on an older build (before 5.22.150) that doesn't need it. Skip to step 4.

**4. Root your instance.** Click **Instances** on the left, tick the checkbox next to your instance, and click **Native Root**. Watch the bar at the bottom of the window until it says it's done. Don't start BlueStacks while it's working.

The **Root** column for that instance now says **Native**, and the button changes to **Disable Native Root** (click it again any time to undo).

**5. Start BlueStacks.** It boots with no security popup, and root apps and root checkers see root. **Done.**

That's all most people need. If you want Magisk, modules, Zygisk or LSPosed, read on.

> [!TIP]
> Not sure what a button does? Hover over it for a short explanation, or click **?** in the top right (or press **F1**) for help on the page you're looking at.

## Which Root Should I Pick?

The **Root** box on the Instances page offers two kinds of root. Pick one per instance.

| | **Native Root** | **Manager Root** |
|---|---|---|
| What it is | BlueStacks' own built-in `su`, switched on | Kyubi (Magisk for emulators) installed into the system image |
| Good for | Root apps, root checkers, `adb shell su` | Everything Native does, plus Magisk modules, Zygisk and LSPosed |
| Manager app | None | The Kyubi app, installed for you |
| How long it takes | Seconds | A few minutes (it downloads Kyubi and boots the instance once) |
| Undo | **Disable Native Root** | **Remove Manager Root** |

**Never run both on the same instance.** They fight over `su`. Manager Root switches Native Root off for you when you install it. If the Root column ever reads **Native + Manager**, click **Disable Native Root**.

> [!NOTE]
> Play Integrity does not pass on any emulator. Google reserves that for its own Google Play Games, so apps that require it won't work here no matter which root or modules you use.

## Magisk, Modules, ReZygisk and LSPosed

<p align="center">
  <img src="docs/screenshots/instances-manager-root.png" width="640" alt="Instances page with Manager Root installed on Tiramisu64: the Root column reads Manager, Manager app reads yes, and Update, Remove app, ReZygisk and LSPosed buttons are shown" />
</p>

1. **Patch the engine first** (Quick Start step 3). Manager Root changes the system image, which only boots on a patched engine.
2. On **Instances**, tick **exactly one** instance and click **Manager Root**, then confirm.
3. Wait. The tool closes BlueStacks, writes Kyubi into the system image, starts the instance, and installs the Kyubi app over ADB. The bar at the bottom shows each step.
4. When it finishes, the Root column reads **Manager** and **Manager app** reads **yes**. A second row of buttons appears:

| Button | What it does |
|---|---|
| **ReZygisk** | Adds Zygisk, which Zygisk modules need. Install this first. |
| **LSPosed** | Adds the LSPosed (Xposed) framework. Needs ReZygisk first. |
| **Update** | Checks for a newer Kyubi and refreshes it. Your app and modules stay. |
| **Manager app** | Only appears if the Kyubi app is missing. Installs it again. |
| **Remove app** | Uninstalls the Kyubi app but leaves root in place. |

5. After adding ReZygisk and LSPosed, click **Restart** once so they load.

To install any other module `.zip`, use the [Modules page](#modules).

> [!IMPORTANT]
> Every instance on the same Android version shares one system image. Manager Root on one Android 13 instance also applies to its Android 13 clones.

For deeper module setups (load order, hiding, specific modules), see the companion guide: **[Root BlueStacks with Kitsune Mask](https://github.com/RobThePCGuy/Root-Bluestacks-with-Kitsune-Mask#magisk-modules--hiding-advanced)**, and ask or share setups in its **[Discussions](https://github.com/RobThePCGuy/Root-Bluestacks-with-Kitsune-Mask/discussions)**.

## Guide to Every Page

The left side of the window has four pages. Across the top: **Toggle theme** switches light and dark, and **?** opens help for the current page. The bar along the bottom shows what the tool is doing during any operation.

### Dashboard

Where BlueStacks was found (edition, version and data folder), the engine patch button, and how many instances are rooted. **Start here.**

The engine button tells you its state:

| Button says | Meaning |
|---|---|
| **Patch BlueStacks Engine (required for root)** (red) | Not patched yet. Click it before rooting. |
| **Engine patched (click to Undo)** (green) | Ready. Clicking restores the original BlueStacks files. |
| **Engine partially patched (click to finish)** (orange) | Some files were patched and some weren't. Click to finish. |
| **Engine status unknown** (grey) | The tool doesn't recognize this build and won't touch it. |

If a BlueStacks update quietly replaces the patched files, the Dashboard shows **"A BlueStacks update undid your engine patch"** with a **Re-patch now** button. See [Keep Root After BlueStacks Updates](#keep-root-after-bluestacks-updates) to stop that happening.

### Instances

Every instance, with its state in columns:

| Column | Shows |
|---|---|
| **Instance** | The instance's name. Tick the box to act on it. |
| **Root** | **Off**, **Native**, **Manager**, or **Native + Manager** (a conflict; switch Native off) |
| **R/W** | **On** if the system disk is writable |
| **Manager app** | **yes** if the Kyubi app is installed, **missing** if root is in but the app isn't |

Buttons:

- **Launch** starts the ticked instance. **Restart** closes BlueStacks and starts it again. Both need exactly one instance ticked.
- **Toggle R/W** makes the system disk writable (or read-only again). Some manual changes need it; leave it off otherwise.
- **Native Root / Manager Root** and the rest are covered in [Which Root Should I Pick?](#which-root-should-i-pick) and [Magisk, Modules, ReZygisk and LSPosed](#magisk-modules-rezygisk-and-lsposed).

Native Root and Toggle R/W work on every ticked instance at once. Everything else works on one at a time. Buttons only appear when they apply, so a fresh instance shows fewer than a rooted one.

If the engine isn't patched yet, a **"Root is locked until the engine is patched"** banner sits at the top with a **Fix it** button that takes you to the Dashboard.

### Modules

<p align="center">
  <img src="docs/screenshots/modules.png" width="560" alt="Modules page: a running instance is selected, a module zip is chosen, and the Push and flash module button is ready" />
</p>

Installs a Magisk module `.zip` into a running instance that has Manager Root.

1. Start the instance (Instances, then **Launch**). It appears in the list once it's running.
2. Select it, click **Browse...**, and choose the module `.zip`.
3. Click **Push and flash module**, then close and reopen the instance.

This page exists because BlueStacks' own file picker hands Magisk an *"Invalid Uri"* it can't open. If the tool can't reach the instance, it drops the `.zip` in the instance's `Download` folder so you can flash it from the Kyubi app.

### Privacy

<p align="center">
  <img src="docs/screenshots/privacy.png" width="560" alt="Privacy page: BlueStacks ads and telemetry section with a Turn off ads and telemetry button and a Lock config file checkbox, and an in-guest tracker block section with an instance selected" />
</p>

Two separate things, both reversible and both optional:

- **BlueStacks ads & telemetry (all instances).** Click **Turn off ads & telemetry** to switch off BlueStacks' own ads, promos and stats uploads. This is what actually stops the ads, because BlueStacks shows them from the Windows side where nothing inside Android can reach. Measured on 5.22.250.1015, the ad and tracker connections went from 40 to 0. Every original setting is recorded, so **Restore BlueStacks defaults** puts them back exactly. BlueStacks sometimes turns a few back on; **Lock config file** prevents that, but also stops BlueStacks saving its own settings, so unlock it before changing anything in BlueStacks.
- **In-guest tracker block.** Blocks known tracker domains for apps running *inside* Android. Pick an instance and click **Block in-guest trackers**; **Remove block** undoes it. It covers every instance on the same Android version and needs the engine patch.

### Help

<p align="center">
  <img src="docs/screenshots/help.png" width="420" alt="The help window for the Instances page, explaining the two ways to root" />
</p>

Click **?** or press **F1** on any page for a short explanation of that page. The help window stays open beside the app and follows you as you switch pages. Its footer shows where the log file is, for when something goes wrong.

## Installation

### Windows (recommended)

1. Download `BlueStacksRootGUI.exe` from **[Releases](https://github.com/RobThePCGuy/BlueStacks-Root-GUI/releases/latest)**.
2. Right-click it and choose **Run as administrator**.

You need **Windows 10 or later** and **administrator rights** (the tool reads the registry, patches files under `Program Files`, and closes BlueStacks). If you forget, it asks for administrator rights itself. You do **not** need to uninstall or downgrade BlueStacks.

Only one copy of the tool can run at a time. Two copies patching the same files at once could damage them, so a second copy refuses to start.

### Mac: BlueStacks Air (Apple Silicon)

> [!IMPORTANT]
> **Apple Silicon only.** The Intel Mac build of BlueStacks is a different product inside (VirtualBox, VHDX disks, an x86 Android). The tool detects it and refuses to touch it, so trying is safe.

1. Download **`BlueStacksRootGUI-macOS.zip`** from **[Releases](https://github.com/RobThePCGuy/BlueStacks-Root-GUI/releases/latest)**, double-click it, and drag **BlueStacksRootGUI** into **Applications**.
2. **Open it the first time.** The app isn't notarized by Apple, so macOS refuses it with *"Apple could not verify..."*. Click **Done**, go to **System Settings → Privacy & Security**, scroll to *"BlueStacksRootGUI.app was blocked to protect your Mac"*, and click **Open Anyway**. Once per version.
3. **Grant App Management when asked.** Rooting writes into `BlueStacks.app`, which macOS only allows for apps you approve. The first time you root, the tool opens **System Settings → Privacy & Security → App Management** for you. Switch **BlueStacksRootGUI** on, choose **Quit & Reopen**, and root again. Redo this after updating the tool, because macOS ties the permission to the exact build.

Nothing else to install. The app carries its own disk tools and uses the `qemu-img` and `adb` inside BlueStacks Air. You won't need your Mac password: App Management is granted to the app itself, and the system image is already writable once it's granted. (For the rare install where it isn't, the tool falls back to a password prompt.)

> [!TIP]
> Prefer Terminal? `xattr -dr com.apple.quarantine /Applications/BlueStacksRootGUI.app` clears the download flag and the app opens normally.

### Run from source

For developers. Releases are built and tested with **Python 3.12**.

**Windows** (in an administrator terminal):

```bash
git clone https://github.com/RobThePCGuy/BlueStacks-Root-GUI.git
cd BlueStacks-Root-GUI
python -m venv venv
.\venv\Scripts\activate
pip install -r requirements.txt
python main.py
```

**Mac:**

```bash
git clone https://github.com/RobThePCGuy/BlueStacks-Root-GUI.git
cd BlueStacks-Root-GUI
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
brew install e2fsprogs        # from source, rooting uses Homebrew's debugfs
python main.py
```

From source on a Mac, App Management goes to your **terminal** app instead of BlueStacksRootGUI.

### Building the apps yourself

You normally don't need to: pushing a version tag (`v*`) runs `release.yml`, which builds both apps and attaches them to the release.

Windows:

```bash
pip install pyinstaller
pyinstaller --onefile --windowed --icon="favicon.ico" --add-data "favicon.ico;." --add-data "tools/e2fsprogs;tools/e2fsprogs" --add-data "magisk_assets;magisk_assets" --name BlueStacksRootGUI main.py
```

Mac:

```bash
brew install e2fsprogs
./tools/build_macos_app.sh
```

Output lands in `dist/`. The Mac script copies Homebrew's `debugfs`/`e2fsck` and their libraries into the bundle, so the result runs on a Mac without Homebrew.

## Rooting BlueStacks Air (Mac)

Set up the app first ([Mac installation](#mac-bluestacks-air-apple-silicon)). BlueStacks Air must have been opened once so its instance exists.

1. **Close BlueStacks**, then open **BlueStacksRootGUI**. The Dashboard shows `AIR v5.21.x` and your data folder.
2. Go to **Instances**, tick your instance, and click **Root (all instances)** for a plain `su`, or **Manager Root** for Kyubi with modules.
3. Wait a couple of minutes. Most of it is unpacking and repacking a 1.7 GB image.
4. **Start BlueStacks.** Root apps, root checkers and `adb shell su` now see root:

```console
$ hd-adb shell "su -c id"
uid=0(root) gid=0(root) groups=0(root),...
```

With **Manager Root**, BlueStacks restarts and the Kyubi app is installed for you. Then **ReZygisk**, **LSPosed** and **Restart** work as they do on Windows, and the **Modules** page appears for any other module `.zip`. Kyubi replaces the plain `su`; the two can't coexist.

**To undo**, click **Remove Root (all instances)** or **Remove Manager Root**. If that was the only change, the original image is put back byte for byte.

How Air differs from Windows:

- **Root covers every instance.** All Air instances boot one shared system image, so there's no per-instance root. That's why the button says *all instances*.
- **A BlueStacks update removes root**, because it replaces that image. The tool notices and stops showing the instance as rooted. Click root again.
- **No R/W toggle**, because Air has nothing to toggle. The Modules page only appears once Kyubi is installed.
- **While rooted, `BlueStacks.app`'s Apple signature no longer checks out.** The system image is part of the signed app, so any change to it breaks the seal. BlueStacks still launches and runs normally, because macOS doesn't re-check an app that's already installed and opened. Undoing restores the original image byte for byte, which repairs the signature exactly.

Everything the tool puts on disk lives outside the app bundle and is removed when you undo: `Root.qcow2.prepatch.bak` (the original image) and `Root.qcow2.modstate.json` (what's currently applied), in `/Users/Shared/Library/Application Support/BlueStacks/`.

## Keep Root After BlueStacks Updates

Root survives normal restarts, but a background **BlueStacks auto-update can replace the patched files and bring the security check back**. If that happens, click **Re-patch now** on the Dashboard. To stop it happening, turn off BlueStacks' two update paths in an administrator terminal:

```powershell
sc.exe stop BstHdUpdaterSvc
sc.exe config BstHdUpdaterSvc start= disabled
schtasks /Change /TN "BlueStacksHelper_nxt" /DISABLE
```

> [!WARNING]
> The scheduled task matters most. Some builds don't install the `BstHdUpdaterSvc` service at all, so the `sc.exe` lines report *"service does not exist."* That's fine. Disable whichever exist. Setting `bst.auto_update="0"` in `bluestacks.conf` does **not** work; BlueStacks ignores it.

## Troubleshooting

When something fails, the bar at the bottom of the window shows the error, and a full log is written to `%TEMP%\BlueStacksRootGUI.log` (the **?** help window shows the exact path). Attach that log when [opening an issue](https://github.com/RobThePCGuy/BlueStacks-Root-GUI/issues).

**No instances listed / "No BlueStacks installations found"**
- Make sure the tool is running as administrator.
- Open BlueStacks once so the instance exists, then reopen the tool.
- Check the registry key for your edition exists: `HKLM\SOFTWARE\BlueStacks_nxt` (Normal), `HKLM\SOFTWARE\BlueStacks_nxt_cn` (China), or `HKLM\SOFTWARE\BlueStacks_msi5` (MSI).
- Last resort: run BlueStacks' official **[BSTCleaner](https://support.bluestacks.com/hc/en-us/articles/360057724751)** and reinstall.

**"Root is locked until the engine is patched"**
- Click **Fix it** (or go to the Dashboard) and patch the engine first.

**Native Root says `su` isn't in the instance yet**
- A brand-new instance only gets its `su` after its first boot. Start it once, close it, and click Native Root again.

**The Root column says "Native + Manager"**
- Both roots are on and will fight. Tick the instance and click **Disable Native Root**.

**"Manager app" says missing, or Manager Root finished but the Kyubi app isn't there**
- The instance probably didn't finish booting in time. Start it, wait until Android is up, then click **Manager app**.

**Root worked, then stopped**
- BlueStacks probably updated and undid the engine patch. Click **Re-patch now** on the Dashboard, then follow [Keep Root After BlueStacks Updates](#keep-root-after-bluestacks-updates).

**"Permission denied" while patching `HD-MultiInstanceManager.exe`**
- The Multi-Instance Manager window was open and locking the file. Current versions close it automatically; update the tool and patch again.

**Installing a module in Kyubi fails with "Invalid Uri"**
- Use the tool's [Modules page](#modules) instead of BlueStacks' file picker.

**R/W doesn't stick**
- Make sure every BlueStacks process is closed (check Task Manager for leftovers), then toggle again.

**BlueStacks won't launch after patching on a work or school PC**
- Patching `HD-Player.exe` breaks its digital signature. PCs that enforce **Windows Defender Application Control** or strict **AppLocker** rules may then block it. Home PCs aren't affected. Click **Engine patched (click to Undo)** to restore the signed original, or use a PC without those policies.

## Version Compatibility

**Windows:**

| BlueStacks version | Works? | Method |
|---|---|---|
| 5.20.x to 5.21.x | Yes | Classic `enable_root_access` rooting |
| 5.22.x before 5.22.150.1014 | Yes | Classic rooting plus the engine patch to clear the security popup |
| 5.22.150.1014 and newer | Yes | Patch mode: engine patch plus the guest `su` patch |

Verified rooted (every instance reports `uid=0`):

| Edition | Registry key | Version | Mode | Android versions verified |
|---|---|---|---|---|
| Normal | `BlueStacks_nxt` | 5.22.232.1002 | patch | 7 (32/64-bit), 9, 11, 13 |
| China | `BlueStacks_nxt_cn` | 5.22.170.6509 | patch | 7 (32/64-bit), 9, 11, 13 |
| MSI | `BlueStacks_msi5` | 5.22.75.6322 | classic | 7 (32/64-bit), 9, 11, 13 |

**Mac:**

| BlueStacks | Works? | Method |
|---|---|---|
| **Air** (Apple Silicon) | Yes | Adds `su`, or Kyubi (Manager Root), to the shared system image |
| **Intel Mac build** | Not yet | Different product inside. Detected and skipped, never modified. |

<details>
<summary><b>Background: the 5.22 "security requirements" popup</b></summary>

**Issue:** BlueStacks 5.22+ (October 2025) shows *"Android system doesn't meet security requirements"* and shuts the instance down when root or R/W is on.

**Cause:** Google replaced SafetyNet with the Play Integrity API in January 2025. BlueStacks 5.22 added a disk-integrity check that detects the modified system and refuses to boot it.

**Fix:** The engine patch disables that check, so downgrading to 5.21 is no longer needed. The old downgrade steps are kept below for reference only.

**History:** [Issue #11](https://github.com/RobThePCGuy/Root-Bluestacks-with-Kitsune-Mask/issues/11) on the companion guide.

</details>

<a id="how-to-downgrade-to-521-legacy"></a>
<details>
<summary><b>How to downgrade to 5.21 (legacy, not needed)</b></summary>

1. Back up your app data and saves.
2. Remove BlueStacks completely with **[BSTCleaner](https://support.bluestacks.com/hc/en-us/articles/360057724751)**.
3. Install a **5.21.x** build (January 2025) from the **[Uptodown archive](https://bluestacks-app-player.en.uptodown.com/windows/versions)**.
4. Turn off auto-updates: see [Keep Root After BlueStacks Updates](#keep-root-after-bluestacks-updates).
5. Root it with this tool as usual.

</details>

## How It Works

*For the curious. None of this is needed to use the tool.*

BlueStacks changed how it locks down root across versions, so the tool uses different methods and picks one automatically from the detected version.

**Classic builds (5.22.130 and older, and MSI).** Setting `bst.instance.<name>.enable_root_access=1` exposes BlueStacks' own guest `su`. On some builds that `su` only lives at `/system/xbin/bstk/su`, off the app `PATH`, so root-checker apps say "not rooted" even though a shell gets `uid=0`. The tool adds a `/system/xbin/su` link offline so apps see it too.

**Patch-mode builds (5.22.150.1014 and newer).** BlueStacks added two locks. `HD-Player.exe` runs a disk-integrity check at boot and force-closes a modified instance, and the guest `su` was rewritten to grant root only to a signed whitelist. The tool defeats both:

1. **Engine patch.** Flips `_isDiskVerificationRequired()` in `HD-Player.exe` to return 0, which disables the integrity shutdown and turns on Developer Mode. It also disables the routine in `HD-MultiInstanceManager.exe` that resets `enable_root_access` to 0.
2. **Guest `su` patch.** Opens the instance's `Data.vhdx` directly (no running instance, no ADB), finds every guest `su`, and flips its `isDeveloperMode()` gate so root works for every app.

Both patches find their targets by byte pattern rather than fixed offsets, so they survive minor BlueStacks rebuilds. Every binary patch keeps a `.prepatch.bak` backup, and every `su` patch records the original bytes, so undo restores the originals exactly.

**Manager Root (Windows).** Installs Kyubi into the instance's system image while it's shut down, using bundled `debugfs`, then boots the instance and installs the Kyubi app over BlueStacks' own ADB. Kyubi is downloaded from its latest release and hash-checked; ReZygisk and LSPosed are pinned versions, also hash-checked.

**BlueStacks Air (Mac).** Air is a different product: a QEMU virtual machine running an arm64 Android 13, and it ships **no `su` at all**. Windows BlueStacks includes a `su` that `enable_root_access` merely unlocks; Air has nothing to unlock, so setting those flags does nothing. The tool adds one instead:

1. Backs up `BlueStacks.app/Contents/img/Root.qcow2` outside the bundle, then converts it to raw with BlueStacks' own `qemu-img`.
2. Writes a 223-byte statically linked arm64 `su` into the guest filesystem with `debugfs`, owned by root with mode `06755`. SELinux is disabled on Air, so a classic setuid binary is enough. The binary is generated by the tool, not downloaded (see `macos_su.py`, which includes its full assembly listing).
3. Checks the filesystem, repacks to qcow2, and writes it back.

The tool also fingerprints the image, so after a BlueStacks update replaces it, the tool reports "not rooted" instead of claiming root you no longer have.

## Development

### Project structure

- `main.py`: entry point. Elevation, single-instance lock, logging, theme, window.
- `views/`: the PyQt5 interface
  - `main_window.py`: the window, page stack, background workers, progress bar
  - `nav_rail.py`: the left-side page list (Dashboard / Instances / Modules / Privacy)
  - `dashboard_page.py`, `instances_page.py`, `modules_page.py`, `privacy_page.py`: the four pages
  - `magisk_controller.py`, `privacy_controller.py`: the actions behind the Manager Root and Privacy buttons
  - `help.py`: the **?** help text, per page, for Windows and Air
  - `progress.py`: the progress bar and step percentages
  - `theme.py`: light and dark themes
  - `engine_rules.py`: patch-gating and update-revert logic, testable without Qt
- `registry_handler.py`: the single detection entry point. Reads BlueStacks from the Windows registry, and delegates to `macos_locator.py` on Mac.
- `config_handler.py`: reads and writes `bluestacks.conf`
- `instance_handler.py`: `.bstk` files, launching, closing BlueStacks processes
- `constants.py`: shared constants, including `APP_VERSION`
- `admin.py`, `platform_support.py`, `win_retry.py`: elevation and platform helpers
- `integrity_patch.py`, `root_persistence.py`: the engine patches, with `.prepatch.bak` backups
- `su_patch.py`, `su_patch_offline.py`: the patch-mode guest `su` patch inside `Data.vhdx`
- `ext4_symlink.py`: the classic/MSI `/system/xbin/su` link via bundled `debugfs` (`tools/e2fsprogs/`)
- `magisk_system.py`, `magisk_payload.py`: Manager Root. Downloads and verifies Kyubi, installs it offline.
- `rezygisk_payload.py`, `lsposed_payload.py`: pinned, hash-verified module downloads
- `adb_handler.py`: module flashing and Kyubi app install over BlueStacks' ADB
- `ad_settings.py`: BlueStacks' own ad and telemetry switches, found by pattern, restorable exactly
- `telemetry_block.py`: the in-guest tracker block via the guest hosts file
- `macos_locator.py`, `macos_root.py`, `macos_su.py`, `macos_kyubi.py`, `macos_hosts.py`: BlueStacks Air detection, root, generated `su`, Kyubi, and tracker block
- `magisk_assets/`: version-pinned files the Kyubi system install needs

### Dependencies

`requirements.txt`: PyQt5, psutil, and pywin32 (Windows only). On Mac from source, install e2fsprogs with Homebrew; the packaged apps bundle their own.

### Updating the screenshots

The README screenshots are generated, not taken by hand. After changing the interface, run this on Windows and commit what changes in `docs/screenshots/`:

```bash
python tools/readme_screenshots.py
```

It builds the real window and feeds it a sample install, so it needs no BlueStacks.

### Running tests

```bash
pip install -r requirements-dev.txt
pytest
```

## Contributing

Contributions are welcome. Please:

- Open an issue to discuss bigger changes before building them.
- Keep the existing code style and structure.
- Use the `logging` module, not prints.
- Run blocking work on a background thread so the window never freezes.
- Put new configurable values in `constants.py`.
- If you change what a button does, update its tooltip, the `?` help in `views/help.py`, this README, and the screenshots (`python tools/readme_screenshots.py`).

## Credits

- **[@AndnixSH](https://github.com/AndnixSH):** the patch-mode method that roots the latest BlueStacks (the `HD-Player.exe` and `HD-MultiInstanceManager.exe` engine patch and the offline `Data.vhdx` guest `su` patch) in [PR #27](https://github.com/RobThePCGuy/BlueStacks-Root-GUI/pull/27), and **BlueStacks Air support** on Apple Silicon Macs in [PR #68](https://github.com/RobThePCGuy/BlueStacks-Root-GUI/pull/68). Without them there would be no root on current BlueStacks without downgrading, and no Mac support at all.
- **[Kyubi](https://github.com/RobThePCGuy/Kyubi):** the Magisk build Manager Root installs, based on [Magisk](https://github.com/topjohnwu/Magisk) by topjohnwu via the Magisk Delta / Kitsune lineage.
- **[@MarkJanzenB](https://github.com/MarkJanzenB):** fixed R/W toggling for instances other than the default in [PR #4](https://github.com/RobThePCGuy/BlueStacks-Root-GUI/pull/4).
- **Maintainer: [@RobThePCGuy](https://github.com/RobThePCGuy):** the original GUI, classic rooting, Manager Root, Kyubi on Air, Privacy, and the hardening around the patch-mode method.

## License

Copyright (C) 2026 Rob Adams Jr ([RobThePCGuy](https://github.com/RobThePCGuy))

This program is free software: you can redistribute it and/or modify it under the terms of the **GNU General Public License v3.0** as published by the Free Software Foundation. It is distributed in the hope that it will be useful, but **WITHOUT ANY WARRANTY**, without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See [LICENSE](LICENSE) for the full text.

In short: you're free to use, study, share and modify it, but anything you redistribute has to stay open under GPLv3 and keep this attribution. Bundled third-party tools (such as `tools/e2fsprogs/`) keep their own licenses; see that folder for details.

---

**Related project:** [Root BlueStacks with Kitsune Mask](https://github.com/RobThePCGuy/Root-Bluestacks-with-Kitsune-Mask/), the full Kitsune Mask, Magisk modules and hiding guide, with [Discussions](https://github.com/RobThePCGuy/Root-Bluestacks-with-Kitsune-Mask/discussions) for help and sharing setups.
