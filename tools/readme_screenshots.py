"""Regenerate the README screenshots in docs/screenshots/.

    python tools/readme_screenshots.py

Builds the real window from the app's own widgets and drives it through the
same setters the app uses, so every label is the app's current text. Only the
install and instance state is supplied, so no BlueStacks install is needed.
Renders the window contents directly (no title bar), so the result is the
same on every run and nothing else on screen can leak into it. Run it on
Windows: the shots show the Windows layout and fonts.
"""
import os
import sys

REPO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(REPO, "docs", "screenshots")
sys.path.insert(0, REPO)
os.chdir(REPO)
os.makedirs(OUT, exist_ok=True)

from PyQt5.QtWidgets import QApplication

app = QApplication(sys.argv)

import constants
from views import theme
from views.main_window import MainWindow
from PyQt5.QtTest import QTest

# No real BlueStacks here: stop the startup scan from replacing supplied state.
MainWindow.initialize_paths_and_instances = lambda self: None

app.setStyleSheet(theme.stylesheet_for(theme.DARK))  # no QSettings write

W, H = 760, 560
NXT = r"C:\ProgramData\BlueStacks_nxt"
T13, P9 = "Tiramisu64 (NXT)", "Pie64 (NXT)"
KYUBI = {"magisk": True, "version": "30.2-kyubi", "components": ["system", "manager"]}


def inst(name, root=False, rw=False):
    return {"patch_mode": True, "root_enabled": root, "original_name": name,
            "display_name": "BlueStacks App Player",
            "rw_mode": constants.MODE_READWRITE if rw else "Readonly",
            "config_path": "c", "data_path": NXT, "install_path": "C:\\bs"}


def new_window():
    w = MainWindow()  # its init timer never fires: we never call app.exec_()
    w.resize(W, H)
    w.move(80, 80)
    return w


def goto(w, key):
    rail = w.nav_rail
    rail.blockSignals(True)
    for k, b in rail._buttons.items():
        b.setChecked(k == key)
    rail.blockSignals(False)
    w.pages.setCurrentWidget(w._pages_by_key[key])


def windows_state(w, data, magisk, engine):
    w.installations = [{"source": "NXT", "patch_mode": True}]
    w._air_mode = False
    w.dashboard_page.set_paths_text(
        "Installations Found:\n  - NXT v5.22.250.1015: " + NXT)
    w.instance_data = data
    w.instances_page.set_air_mode(False)
    w.instances_page.set_instances(data, preserve_selection=False)
    w.instances_page.set_magisk_statuses(magisk)
    w._refresh_patch_ui(engine)


def tick(w, uid):
    w.instances_page.checkboxes[uid].setChecked(True)


def shoot(w, name):
    w.show()
    QTest.qWait(300)
    pix = w.grab()
    pix.save(os.path.join(OUT, name), "PNG")
    print("saved", name, pix.width(), pix.height())
    w.hide()


# 1. First run: engine not patched yet.
w = new_window()
windows_state(w, {T13: inst("Tiramisu64"), P9: inst("Pie64")}, {T13: None, P9: None},
              "unpatched")
goto(w, "dashboard")
shoot(w, "dashboard-unpatched.png")

# 3. Engine patched, one instance ticked, Native Root on.
w = new_window()
windows_state(w, {T13: inst("Tiramisu64", root=True), P9: inst("Pie64")},
              {T13: None, P9: None}, "patched")
goto(w, "dashboard")
shoot(w, "dashboard-patched.png")
goto(w, "instances")
tick(w, T13)
shoot(w, "instances-native-root.png")

# 5. Manager Root (Kyubi) in, module buttons showing.
w = new_window()
windows_state(w, {T13: inst("Tiramisu64"), P9: inst("Pie64")},
              {T13: KYUBI, P9: None}, "patched")
goto(w, "instances")
tick(w, T13)
shoot(w, "instances-manager-root.png")

# 6. Modules: running instance picked, module chosen.
goto(w, "modules")
w.modules_page.set_running_instances([T13])
next(iter(w.modules_page._radios.values())).setChecked(True)
w.modules_page.set_zip_path(r"C:\Users\you\Downloads\my-module.zip")
shoot(w, "modules.png")

# 7. Privacy: ads on, one instance picked for the guest block.
goto(w, "privacy")
w.privacy_page.set_ad_status(None, total_switches=27)
w.privacy_page.set_instances({T13: None, P9: None})
w.privacy_page._radios[T13].setChecked(True)
shoot(w, "privacy.png")

# 8. Help dialog over the Instances page.
goto(w, "instances")
w.show()
w._show_help()
d = w._help_dialog
d.show_page("instances", False)
d.move(140, 60)
d.show()
QTest.qWait(300)
d.grab().save(
    os.path.join(OUT, "help.png"), "PNG")
print("saved help.png")
d.hide()
w.hide()
