<div align="center">
    <pre>
      __         .___             .__     
     |  | __   __| _/____    _____|  |__  
     |  |/ /  / __ |\__  \  /  ___/  |  \ 
     |    <  / /_/ | / __ \_\___ \|   Y  \
     |__|_ \ \____ |(____  /____  >___|  /
          \/      \/     \/     \/     \/ 
    </pre>
</div>
<p align="center">
    Horizontal widget dashboard and addon host for kshell.
</p>
<p align="center">
    <img src="https://img.shields.io/badge/python-3.9+-blue?style=flat-square" alt="Python">
    <img src="https://img.shields.io/badge/platform-macOS-lightgrey?style=flat-square" alt="Platform">
    <img src="https://img.shields.io/badge/ktools-2.0.0+-brightgreen?style=flat-square" alt="ktools">
</p>

⠀

## What is kdash?
kdash is a `kshell` tab plugin that turns your shell into a horizontally scrollable widget board with 14 built-in widgets, drag-and-drop grid placement, and support for external dashboard addons.

## Screenshots section

<div align="center">
<table>
  <tr>
    <td align="center"><b>Light Mode</b><br><img src="kdash_light.png" alt="Light Mode" width="420"></td>
    <td align="center"><b>Dark Mode</b><br><img src="kdash_dark.png" alt="Dark Mode" width="420"></td>
  </tr>
</table>
</div>

## Features
- **14 Built-In Widgets:** Compact and wide digital clocks, world clock (LON, NYC, TYO defaults), local weather, CPU/RAM monitors, battery status, disk storage, 4-slot Quick Launch, monthly calendar, countdown timer, calculator, Now Playing media controls, and a to-do list.
- **Snap-to-Grid Board:** Arrange `2x2`, `2x4`, `4x2`, and `4x4` cards across a 3-row canvas that expands horizontally as you add more widgets.
- **Edit Mode & Quick Controls:** Right-click the canvas or any card to switch into edit mode, drag cards to open grid slots, open per-widget settings (`⚙`) where available, or remove widgets.
- **Live Sync & Persistent Layout:** Positions, layout changes, and widget-specific state stay saved across restarts and adapt automatically to light and dark themes.
- **Extensible Catalog:** Automatically discovers compatible `kdashaddon_*` and `kdashboardaddon_*` plugins alongside built-in cards.

## How to Use (For Users)
1. Install both `kshell` and `kshelladdon_kdash` into your ktools `plugins` directory and restart ktools.
2. Open kshell (`Alt + Space` by default) and switch to the `dashboard` tab.
3. Right-click anywhere on the dashboard background (or click a card) to toggle edit mode, add widgets from the catalog, configure supported cards via `⚙`, or remove cards.
4. Drag cards in edit mode to snap them onto nearby free grid slots, and scroll horizontally to browse wider layouts.

---

## For Developers

### 1. Architecture & Implementation
`kshelladdon_kdash` acts as both a `kshell` tab extension and an addon host for external widget plugins (`kdashaddon_*`, `kdashboardaddon_*`):

- **Tab Registration:** `Plugin.register_with_kshell()` schedules on a `250 ms` single-shot `QTimer`, locates the `kshell` plugin via `ktools.plugins`, and registers `KDashTab` under `shell.register_tab("kdash", "dashboard", self.widget)`.
- **Grid Geometry & Canvas:** `KDashTab` embeds a horizontal `QScrollArea` (`setFixedHeight(374)`) over a `QWidget` canvas (`total_w = max(max_x + 30, 746)`, height `370`). Slots use `START_X = 20`, `START_Y = 15`, `COL_STEP = 115`, `ROW_STEP = 115`, and `MAX_ROWS = 3`:
  - `"2x2"` -> `100 x 100` (`1 x 1` cells)
  - `"2x4"` -> `100 x 215` (`1 x 2` cells)
  - `"4x2"` -> `215 x 100` (`2 x 1` cells)
  - `"4x4"` -> `215 x 215` (`2 x 2` cells)
  Dragging in edit mode snaps cards to `find_nearest_free_slot(occupied, target_col, target_row, span_cols, span_rows, exclude_id)` on `mouseReleaseEvent`.
- **Card Wrapper & Edit Mode:** `DashboardWidgetCard` wraps each inner widget, sets `inner_widget.tab = tab`, forwards mouse transparency (`WA_TransparentForMouseEvents`) during edit mode, shows a `22 px` top `edit_bar` with `⚙` (when `open_settings` or `toggle_format` exists) and delete controls, and delegates `contextMenuEvent` to `inner_widget.get_context_menu_actions(menu)` above `"remove widget"`.
- **External Addon Discovery:** `Plugin.discover_external_addons()` runs on a `600 ms` single-shot `QTimer` (after `ktools` finishes loading all plugins), scans `ktools.plugins` for keys starting with `kdashaddon_` or `kdashboardaddon_`, calls `get_kdash_widgets()` on each, and registers returned descriptors via `register_widget(widget_id, widget_info)`.
- **Focus & Theme Integration:** `KDashTab` and `DashboardWidgetCard` call `win.release_keyboard_focus()` on press/context-menu events (needed in `kshell` desktop mode) and propagate `update_display()` -> `update_theme()` down to every `card.inner_widget.update_theme()`.

### 2. Configuration, Dependencies & Hooks
- **Manifest (`inf.json`):**
  - `name`: `"kshelladdon kdash"`
  - `ktools_version`: `"2.0.0"`
  - `preserve`: `["kdash.json"]`
  - `dependencies`: `[]` (requires `kshell` loaded at runtime to mount the tab)
- **Config File (`kdash.json`):** Stored in the plugin directory and managed through `Plugin._save_config()`. Built-in widgets receive `(ktools, config, save_config)` and store user state in `config`, alongside `DEFAULT_QUICKLAUNCH_APPS` (`Terminal`, `Finder`, `System Settings`, `Activity Monitor`) and `DEFAULT_WORLDCLOCK_CITIES` (`lon`, `nyc`, `tyo`).
- **Lifecycle & Cleanup (`unload()`):** Calls `self.widget.cleanup()` (which calls `cleanup()` on each `DashboardWidgetCard` and its `inner_widget`), unregisters the `"kdash"` tab from `kshell.shell`, and calls `deleteLater()` on the widget.

### 3. API & Extending (`kdashaddon_*`)
External widget plugins must be named `kdashaddon_<name>` (or `kdashboardaddon_<name>`) so `Plugin.discover_external_addons()` detects them automatically, and can also call `register_widget` / `unregister_widget` dynamically:

- **`get_kdash_widgets()` (on external addon `Plugin`):** Returns a dict mapping unique `widget_id` strings to metadata dicts:
  - `title` (`str`): Display title shown in the catalog dialog (falls back to `widget_id`).
  - `size` (`str`): `"2x2"`, `"2x4"`, `"4x2"`, or `"4x4"`.
  - `is_addon` (`bool`, optional): When truthy, shows an `addon` badge in the catalog dialog.
  - `factory` (`callable`): `factory(ktools, config, save_config) -> QWidget`.
- **Dynamic Host Methods (`kshelladdon_kdash` `Plugin`):**
  - `register_widget(widget_id, widget_info)`: Registers or replaces a widget definition and refreshes active dashboard state.
  - `unregister_widget(widget_id, remove_from_config=False)`: Removes a widget definition from the host registry and optionally purges its saved config layout.
- **Inner Widget Contract:** Returned `QWidget` instances receive `.tab` from `DashboardWidgetCard` and may implement:
  - `update_theme()`: Re-apply styles when ktools toggles light/dark appearance.
  - `open_settings()` or `toggle_format()`: Adds a `⚙` button to the card edit bar.
  - `get_context_menu_actions(menu)`: Appends custom `QAction` entries above `"remove widget"`.
  - `cleanup()`: Stops worker threads or `QTimer` instances when removed or unloaded.

### 4. Reference Template (`kdashaddon_example`)

```python
from PyQt6.QtCore import Qt, QTimer
from PyQt6.QtWidgets import QLabel, QVBoxLayout, QWidget


class ExampleCard(QWidget):
    def __init__(self, ktools, config, save_config):
        super().__init__()
        self.ktools = ktools
        self.config = config
        self.save_config = save_config
        self.count = self.config.get("example_count", 0)

        layout = QVBoxLayout(self)
        layout.setContentsMargins(10, 10, 10, 10)
        self.label = QLabel(f"count: {self.count}")
        self.label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        layout.addWidget(self.label)

        self.timer = QTimer(self)
        self.timer.timeout.connect(self.update_theme)
        self.timer.start(60000)
        self.update_theme()

    def mousePressEvent(self, event):
        if event.button() == Qt.MouseButton.LeftButton:
            self.count += 1
            self.config["example_count"] = self.count
            self.label.setText(f"count: {self.count}")
            self.save_config()
        super().mousePressEvent(event)

    def update_theme(self):
        dark = self.ktools.is_dark_mode()
        fg = "#F2F2F7" if dark else "#1C1C1E"
        bg = "rgba(38, 38, 42, 0.72)" if dark else "rgba(255, 255, 255, 0.78)"
        self.label.setStyleSheet(
            f"color: {fg}; background: {bg}; border-radius: 10px; font-family: 'Menlo'; font-size: 12px;"
        )

    def cleanup(self):
        self.timer.stop()


class Plugin:
    def __init__(self, ktools):
        self.ktools = ktools
        QTimer.singleShot(300, self._register_late)

    def get_kdash_widgets(self):
        return {
            "example_counter": {
                "title": "example counter",
                "size": "2x2",
                "is_addon": True,
                "factory": lambda kt, cfg, save: ExampleCard(kt, cfg, save),
            }
        }

    def _register_late(self):
        kdash = self.ktools.plugins.get("kshelladdon_kdash")
        if kdash:
            for wid, info in self.get_kdash_widgets().items():
                kdash.register_widget(wid, info)

    def unload(self):
        kdash = self.ktools.plugins.get("kshelladdon_kdash")
        if kdash:
            kdash.unregister_widget("example_counter")
```
