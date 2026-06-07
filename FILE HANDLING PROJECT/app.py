"""
FileForge — File Manager Desktop App
Built with PyQt5. Run with: python fileforge.py
"""

import sys
import os
from pathlib import Path
from PyQt5.QtWidgets import (
    QApplication, QMainWindow, QWidget, QVBoxLayout, QHBoxLayout,
    QLabel, QPushButton, QLineEdit, QTextEdit, QListWidget, QListWidgetItem,
    QStackedWidget, QFrame, QButtonGroup, QMessageBox, QFileDialog,
    QSizePolicy, QSpacerItem, QRadioButton, QGroupBox
)
from PyQt5.QtCore import Qt, QSize
from PyQt5.QtGui import QFont, QColor, QPalette, QIcon


DARK = {
    "bg":         "#1c1c1a",
    "surface":    "#252523",
    "surface2":   "#2e2e2b",
    "border":     "#3a3a37",
    "text":       "#f0ede6",
    "text2":      "#b4b2a9",
    "text3":      "#888780",
    "accent":     "#f0ede6",
    "success_bg": "#173404",
    "success_fg": "#c0dd97",
    "danger_bg":  "#501313",
    "danger_fg":  "#f09595",
    "info_bg":    "#042c53",
    "info_fg":    "#85b7eb",
    "tab_active_bg": "#f0ede6",
    "tab_active_fg": "#1c1c1a",
}

STYLESHEET = """
QMainWindow, QWidget#root {
    background-color: #1c1c1a;
}
QWidget {
    background-color: #1c1c1a;
    color: #f0ede6;
    font-family: "Courier New", Courier, monospace;
    font-size: 13px;
}
QLabel#heading {
    font-size: 15px;
    font-weight: bold;
    color: #f0ede6;
    letter-spacing: -0.5px;
}
QLabel#subheading {
    font-size: 10px;
    color: #888780;
    letter-spacing: 1px;
}
QLabel#section {
    font-size: 10px;
    color: #888780;
    letter-spacing: 2px;
    text-transform: uppercase;
}
QLabel#output_success {
    background-color: #173404;
    color: #c0dd97;
    border: 1px solid rgba(192,221,151,0.3);
    border-radius: 8px;
    padding: 8px 12px;
    font-size: 12px;
}
QLabel#output_error {
    background-color: #501313;
    color: #f09595;
    border: 1px solid rgba(240,149,149,0.3);
    border-radius: 8px;
    padding: 8px 12px;
    font-size: 12px;
}
QLabel#output_info {
    background-color: #042c53;
    color: #85b7eb;
    border: 1px solid rgba(133,183,235,0.3);
    border-radius: 8px;
    padding: 8px 12px;
    font-size: 12px;
}
QTextEdit#content_view {
    background-color: #042c53;
    color: #85b7eb;
    border: 1px solid rgba(133,183,235,0.3);
    border-radius: 8px;
    padding: 8px 12px;
    font-size: 12px;
}
QLineEdit {
    background-color: #252523;
    color: #f0ede6;
    border: 1px solid #3a3a37;
    border-radius: 8px;
    padding: 7px 10px;
    font-size: 13px;
    font-family: "Courier New", Courier, monospace;
}
QLineEdit:focus {
    border: 1px solid #888780;
}
QTextEdit {
    background-color: #252523;
    color: #f0ede6;
    border: 1px solid #3a3a37;
    border-radius: 8px;
    padding: 7px 10px;
    font-size: 13px;
    font-family: "Courier New", Courier, monospace;
}
QTextEdit:focus {
    border: 1px solid #888780;
}
QPushButton#primary {
    background-color: #f0ede6;
    color: #1c1c1a;
    border: none;
    border-radius: 8px;
    padding: 8px 18px;
    font-size: 12px;
    font-weight: bold;
    letter-spacing: 0.5px;
    font-family: "Courier New", Courier, monospace;
}
QPushButton#primary:hover { background-color: #d3d1c7; }
QPushButton#primary:pressed { background-color: #b4b2a9; }
QPushButton#danger {
    background-color: transparent;
    color: #f09595;
    border: 1px solid rgba(240,149,149,0.4);
    border-radius: 8px;
    padding: 8px 18px;
    font-size: 12px;
    font-weight: bold;
    letter-spacing: 0.5px;
    font-family: "Courier New", Courier, monospace;
}
QPushButton#danger:hover { background-color: #501313; }
QPushButton#danger:pressed { background-color: #3a0d0d; }
QPushButton#tab {
    background-color: #252523;
    color: #888780;
    border: 1px solid #3a3a37;
    border-radius: 8px;
    padding: 10px 6px;
    font-size: 10px;
    letter-spacing: 1px;
    font-family: "Courier New", Courier, monospace;
    min-width: 80px;
}
QPushButton#tab:hover {
    background-color: #2e2e2b;
    color: #f0ede6;
    border-color: #888780;
}
QPushButton#tab_active {
    background-color: #f0ede6;
    color: #1c1c1a;
    border: 1px solid #f0ede6;
    border-radius: 8px;
    padding: 10px 6px;
    font-size: 10px;
    font-weight: bold;
    letter-spacing: 1px;
    font-family: "Courier New", Courier, monospace;
    min-width: 80px;
}
QListWidget {
    background-color: #252523;
    border: 1px solid #3a3a37;
    border-radius: 8px;
    padding: 4px;
    font-size: 12px;
    font-family: "Courier New", Courier, monospace;
}
QListWidget::item {
    color: #f0ede6;
    padding: 7px 8px;
    border-radius: 6px;
}
QListWidget::item:selected {
    background-color: #3a3a37;
    color: #f0ede6;
}
QListWidget::item:hover {
    background-color: #2e2e2b;
}
QRadioButton {
    color: #b4b2a9;
    font-size: 12px;
    spacing: 6px;
    font-family: "Courier New", Courier, monospace;
}
QRadioButton::indicator {
    width: 14px;
    height: 14px;
    border-radius: 7px;
    border: 1px solid #888780;
    background: #252523;
}
QRadioButton::indicator:checked {
    background: #f0ede6;
    border-color: #f0ede6;
}
QFrame#card {
    background-color: #252523;
    border: 1px solid #3a3a37;
    border-radius: 12px;
}
QFrame#divider {
    color: #3a3a37;
    background-color: #3a3a37;
}
QScrollBar:vertical {
    background: #1c1c1a;
    width: 6px;
    border-radius: 3px;
}
QScrollBar::handle:vertical {
    background: #3a3a37;
    border-radius: 3px;
    min-height: 30px;
}
QScrollBar::add-line:vertical, QScrollBar::sub-line:vertical { height: 0; }
"""


class FileForge(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("FileForge — File Manager")
        self.setMinimumSize(640, 560)
        self.resize(680, 620)

        # Working directory — defaults to user home, changeable via Browse
        self.work_dir = Path.home()

        root = QWidget()
        root.setObjectName("root")
        self.setCentralWidget(root)
        root_layout = QVBoxLayout(root)
        root_layout.setContentsMargins(20, 20, 20, 20)
        root_layout.setSpacing(14)

        # ── Header ────────────────────────────────────────────────────────
        header = QHBoxLayout()
        logo = QLabel("⬛")
        logo.setFixedSize(36, 36)
        logo.setAlignment(Qt.AlignCenter)
        logo.setStyleSheet(
            "background:#f0ede6; border-radius:8px; font-size:18px; color:#1c1c1a;"
        )

        title_col = QVBoxLayout()
        title_col.setSpacing(1)
        t = QLabel("FileForge")
        t.setObjectName("heading")
        s = QLabel("FILE HANDLING SYSTEM")
        s.setObjectName("subheading")
        title_col.addWidget(t)
        title_col.addWidget(s)

        # Working dir row
        dir_row = QHBoxLayout()
        self.dir_label = QLabel(str(self.work_dir))
        self.dir_label.setStyleSheet("color:#888780; font-size:11px;")
        self.dir_label.setMaximumWidth(320)
        browse_btn = QPushButton("browse")
        browse_btn.setObjectName("primary")
        browse_btn.setFixedHeight(28)
        browse_btn.setFixedWidth(70)
        browse_btn.setStyleSheet(
            "QPushButton{font-size:10px;padding:4px 10px;background:#2e2e2b;color:#b4b2a9;"
            "border:1px solid #3a3a37;border-radius:6px;}"
            "QPushButton:hover{background:#3a3a37;color:#f0ede6;}"
        )
        browse_btn.clicked.connect(self.browse_dir)
        dir_row.addWidget(QLabel("📁"))
        dir_row.addWidget(self.dir_label)
        dir_row.addStretch()
        dir_row.addWidget(browse_btn)

        right_col = QVBoxLayout()
        right_col.setSpacing(3)
        right_col.addLayout(dir_row)

        header.addWidget(logo)
        header.addSpacing(8)
        header.addLayout(title_col)
        header.addSpacing(20)
        header.addLayout(right_col)
        header.addStretch()
        root_layout.addLayout(header)

        # ── Tabs ──────────────────────────────────────────────────────────
        tab_row = QHBoxLayout()
        tab_row.setSpacing(6)
        self.tabs = []
        tab_defs = [
            ("CREATE", "create"),
            ("READ",   "read"),
            ("UPDATE", "update"),
            ("DELETE", "delete"),
        ]
        for label, name in tab_defs:
            btn = QPushButton(label)
            btn.setObjectName("tab")
            btn.clicked.connect(lambda checked, n=name: self.switch_tab(n))
            tab_row.addWidget(btn)
            self.tabs.append((name, btn))
        root_layout.addLayout(tab_row)

        # ── Stack ─────────────────────────────────────────────────────────
        self.stack = QStackedWidget()
        self.stack.addWidget(self.build_create())
        self.stack.addWidget(self.build_read())
        self.stack.addWidget(self.build_update())
        self.stack.addWidget(self.build_delete())
        root_layout.addWidget(self.stack)

        self.setStyleSheet(STYLESHEET)
        self.switch_tab("create")

    # ── Directory browser ─────────────────────────────────────────────────
    def browse_dir(self):
        d = QFileDialog.getExistingDirectory(self, "Select working directory", str(self.work_dir))
        if d:
            self.work_dir = Path(d)
            self.dir_label.setText(str(self.work_dir))
            self.refresh_file_lists()

    def refresh_file_lists(self):
        self.refresh_list(self.read_list)
        self.refresh_list(self.delete_list)

    def refresh_list(self, list_widget):
        list_widget.clear()
        try:
            for f in sorted(self.work_dir.iterdir()):
                if f.is_file():
                    size = f.stat().st_size
                    item = QListWidgetItem(f"  {f.name}   ({size}B)")
                    item.setData(Qt.UserRole, f.name)
                    list_widget.addItem(item)
        except Exception:
            pass

    # ── Tab switching ─────────────────────────────────────────────────────
    def switch_tab(self, name):
        idx = {"create": 0, "read": 1, "update": 2, "delete": 3}[name]
        self.stack.setCurrentIndex(idx)
        for tab_name, btn in self.tabs:
            btn.setObjectName("tab_active" if tab_name == name else "tab")
            btn.setStyle(btn.style())  # force style refresh
        if name in ("read", "delete"):
            self.refresh_file_lists()

    # ── Helpers ───────────────────────────────────────────────────────────
    def full_path(self, name):
        return self.work_dir / name

    def set_out(self, label: QLabel, msg: str, kind: str):
        """kind: success | error | info"""
        label.setText(msg)
        label.setObjectName(f"output_{kind}")
        label.setStyle(label.style())
        label.setVisible(True)

    def card(self):
        f = QFrame()
        f.setObjectName("card")
        return f

    def section_label(self, text):
        l = QLabel(text.upper())
        l.setObjectName("section")
        return l

    # ─────────────────────────────────────────────────────────────────────
    # CREATE panel
    # ─────────────────────────────────────────────────────────────────────
    def build_create(self):
        w = QWidget()
        layout = QVBoxLayout(w)
        layout.setContentsMargins(0, 0, 0, 0)
        layout.setSpacing(10)

        card = self.card()
        cl = QVBoxLayout(card)
        cl.setContentsMargins(16, 16, 16, 16)
        cl.setSpacing(8)

        cl.addWidget(self.section_label("▸ create new file"))

        cl.addWidget(QLabel("file name"))
        self.c_name = QLineEdit()
        self.c_name.setPlaceholderText("notes.txt")
        cl.addWidget(self.c_name)

        cl.addWidget(QLabel("content"))
        self.c_content = QTextEdit()
        self.c_content.setPlaceholderText("Enter file content here...")
        self.c_content.setFixedHeight(110)
        cl.addWidget(self.c_content)

        btn = QPushButton("✓  create file")
        btn.setObjectName("primary")
        btn.clicked.connect(self.do_create)
        cl.addWidget(btn)

        self.c_out = QLabel()
        self.c_out.setWordWrap(True)
        self.c_out.setVisible(False)
        cl.addWidget(self.c_out)

        layout.addWidget(card)
        layout.addStretch()
        return w

    def do_create(self):
        name = self.c_name.text().strip()
        content = self.c_content.toPlainText()
        if not name:
            return self.set_out(self.c_out, "⚠  please enter a file name.", "error")
        path = self.full_path(name)
        if path.exists():
            return self.set_out(self.c_out, f'✗  "{name}" already exists.', "error")
        try:
            path.write_text(content, encoding="utf-8")
            self.set_out(self.c_out, f'✓  "{name}" created ({path.stat().st_size}B).', "success")
            self.c_name.clear()
            self.c_content.clear()
        except Exception as e:
            self.set_out(self.c_out, f"✗  error: {e}", "error")

    # ─────────────────────────────────────────────────────────────────────
    # READ panel
    # ─────────────────────────────────────────────────────────────────────
    def build_read(self):
        w = QWidget()
        layout = QVBoxLayout(w)
        layout.setContentsMargins(0, 0, 0, 0)
        layout.setSpacing(10)

        card = self.card()
        cl = QVBoxLayout(card)
        cl.setContentsMargins(16, 16, 16, 16)
        cl.setSpacing(8)

        cl.addWidget(self.section_label("▸ read file"))

        cl.addWidget(QLabel("files in working directory"))
        self.read_list = QListWidget()
        self.read_list.setFixedHeight(100)
        self.read_list.itemClicked.connect(
            lambda item: self.r_name.setText(item.data(Qt.UserRole))
        )
        cl.addWidget(self.read_list)

        cl.addWidget(QLabel("or enter file name"))
        self.r_name = QLineEdit()
        self.r_name.setPlaceholderText("notes.txt")
        cl.addWidget(self.r_name)

        btn = QPushButton("◎  read file")
        btn.setObjectName("primary")
        btn.clicked.connect(self.do_read)
        cl.addWidget(btn)

        self.r_out = QTextEdit()
        self.r_out.setObjectName("content_view")
        self.r_out.setReadOnly(True)
        self.r_out.setFixedHeight(100)
        self.r_out.setVisible(False)
        cl.addWidget(self.r_out)

        layout.addWidget(card)
        layout.addStretch()
        return w

    def do_read(self):
        name = self.r_name.text().strip()
        if not name:
            return
        path = self.full_path(name)
        if not path.exists():
            self.r_out.setVisible(False)
            return
        try:
            content = path.read_text(encoding="utf-8")
            self.r_out.setPlainText(content if content else "(empty file)")
            self.r_out.setVisible(True)
        except Exception as e:
            self.r_out.setPlainText(f"error: {e}")
            self.r_out.setVisible(True)

    # ─────────────────────────────────────────────────────────────────────
    # UPDATE panel
    # ─────────────────────────────────────────────────────────────────────
    def build_update(self):
        w = QWidget()
        layout = QVBoxLayout(w)
        layout.setContentsMargins(0, 0, 0, 0)
        layout.setSpacing(10)

        card = self.card()
        cl = QVBoxLayout(card)
        cl.setContentsMargins(16, 16, 16, 16)
        cl.setSpacing(8)

        cl.addWidget(self.section_label("▸ update file"))

        cl.addWidget(QLabel("file name"))
        self.u_name = QLineEdit()
        self.u_name.setPlaceholderText("notes.txt")
        cl.addWidget(self.u_name)

        cl.addWidget(QLabel("operation"))
        radio_row = QHBoxLayout()
        radio_row.setSpacing(16)
        self.u_rename = QRadioButton("rename")
        self.u_append = QRadioButton("append")
        self.u_overwrite = QRadioButton("overwrite")
        self.u_rename.setChecked(True)
        self.u_rename.toggled.connect(self.update_op_changed)
        self.u_append.toggled.connect(self.update_op_changed)
        self.u_overwrite.toggled.connect(self.update_op_changed)
        radio_row.addWidget(self.u_rename)
        radio_row.addWidget(self.u_append)
        radio_row.addWidget(self.u_overwrite)
        radio_row.addStretch()
        cl.addLayout(radio_row)

        # rename row
        self.u_rename_widget = QWidget()
        rnl = QVBoxLayout(self.u_rename_widget)
        rnl.setContentsMargins(0, 0, 0, 0)
        rnl.setSpacing(4)
        rnl.addWidget(QLabel("new file name"))
        self.u_newname = QLineEdit()
        self.u_newname.setPlaceholderText("new-name.txt")
        rnl.addWidget(self.u_newname)
        cl.addWidget(self.u_rename_widget)

        # content row
        self.u_content_widget = QWidget()
        ucl = QVBoxLayout(self.u_content_widget)
        ucl.setContentsMargins(0, 0, 0, 0)
        ucl.setSpacing(4)
        ucl.addWidget(QLabel("content"))
        self.u_content = QTextEdit()
        self.u_content.setPlaceholderText("Enter content...")
        self.u_content.setFixedHeight(80)
        ucl.addWidget(self.u_content)
        self.u_content_widget.setVisible(False)
        cl.addWidget(self.u_content_widget)

        btn = QPushButton("↻  apply update")
        btn.setObjectName("primary")
        btn.clicked.connect(self.do_update)
        cl.addWidget(btn)

        self.u_out = QLabel()
        self.u_out.setWordWrap(True)
        self.u_out.setVisible(False)
        cl.addWidget(self.u_out)

        layout.addWidget(card)
        layout.addStretch()
        return w

    def update_op_changed(self):
        is_rename = self.u_rename.isChecked()
        self.u_rename_widget.setVisible(is_rename)
        self.u_content_widget.setVisible(not is_rename)

    def do_update(self):
        name = self.u_name.text().strip()
        if not name:
            return self.set_out(self.u_out, "⚠  please enter a file name.", "error")
        path = self.full_path(name)
        if not path.exists():
            return self.set_out(self.u_out, f'✗  "{name}" does not exist.', "error")

        try:
            if self.u_rename.isChecked():
                new_name = self.u_newname.text().strip()
                if not new_name:
                    return self.set_out(self.u_out, "⚠  please enter a new file name.", "error")
                new_path = self.full_path(new_name)
                if new_path.exists():
                    return self.set_out(self.u_out, f'✗  "{new_name}" already exists.', "error")
                path.rename(new_path)
                self.set_out(self.u_out, f'✓  renamed "{name}" → "{new_name}".', "success")
                self.u_name.clear()
            elif self.u_append.isChecked():
                data = self.u_content.toPlainText()
                with open(path, "a", encoding="utf-8") as f:
                    f.write("\n" + data)
                self.set_out(self.u_out, f'✓  content appended to "{name}".', "success")
            else:  # overwrite
                data = self.u_content.toPlainText()
                path.write_text(data, encoding="utf-8")
                self.set_out(self.u_out, f'✓  "{name}" overwritten.', "success")
        except Exception as e:
            self.set_out(self.u_out, f"✗  error: {e}", "error")

    # ─────────────────────────────────────────────────────────────────────
    # DELETE panel
    # ─────────────────────────────────────────────────────────────────────
    def build_delete(self):
        w = QWidget()
        layout = QVBoxLayout(w)
        layout.setContentsMargins(0, 0, 0, 0)
        layout.setSpacing(10)

        card = self.card()
        cl = QVBoxLayout(card)
        cl.setContentsMargins(16, 16, 16, 16)
        cl.setSpacing(8)

        cl.addWidget(self.section_label("▸ delete file"))

        cl.addWidget(QLabel("files in working directory"))
        self.delete_list = QListWidget()
        self.delete_list.setFixedHeight(100)
        self.delete_list.itemClicked.connect(
            lambda item: self.d_name.setText(item.data(Qt.UserRole))
        )
        cl.addWidget(self.delete_list)

        cl.addWidget(QLabel("or enter file name"))
        self.d_name = QLineEdit()
        self.d_name.setPlaceholderText("notes.txt")
        cl.addWidget(self.d_name)

        btn = QPushButton("⌫  delete file")
        btn.setObjectName("danger")
        btn.clicked.connect(self.do_delete)
        cl.addWidget(btn)

        self.d_out = QLabel()
        self.d_out.setWordWrap(True)
        self.d_out.setVisible(False)
        cl.addWidget(self.d_out)

        layout.addWidget(card)
        layout.addStretch()
        return w

    def do_delete(self):
        name = self.d_name.text().strip()
        if not name:
            return self.set_out(self.d_out, "⚠  please enter a file name.", "error")
        path = self.full_path(name)
        if not path.exists():
            return self.set_out(self.d_out, f'✗  "{name}" does not exist.', "error")

        confirm = QMessageBox(self)
        confirm.setWindowTitle("Confirm delete")
        confirm.setText(f'Delete "{name}"? This cannot be undone.')
        confirm.setStyleSheet(STYLESHEET + "QMessageBox{background:#252523;}")
        confirm.setStandardButtons(QMessageBox.Yes | QMessageBox.No)
        confirm.setDefaultButton(QMessageBox.No)
        if confirm.exec_() != QMessageBox.Yes:
            return

        try:
            path.unlink()
            self.set_out(self.d_out, f'✓  "{name}" deleted.', "success")
            self.d_name.clear()
            self.refresh_file_lists()
        except Exception as e:
            self.set_out(self.d_out, f"✗  error: {e}", "error")


def main():
    app = QApplication(sys.argv)
    app.setApplicationName("FileForge")
    win = FileForge()
    win.show()
    sys.exit(app.exec_())


if __name__ == "__main__":
    main()