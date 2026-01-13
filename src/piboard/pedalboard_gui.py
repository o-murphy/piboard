#!/usr/bin/env python3
"""
PySide6 GUI for pedalboard constructor.
Linear chain: Inputs -> slot 1 -> slot 2 -> ... -> slot 6 -> Outputs
"""

import sys
import signal
from PySide6.QtWidgets import (
    QApplication, QMainWindow, QWidget, QVBoxLayout, QHBoxLayout,
    QComboBox, QLabel, QTextEdit, QPushButton, QGroupBox, QGridLayout, QCheckBox
)
from PySide6.QtCore import Qt, QTimer
from PySide6.QtGui import QFont

from .pedalboard_generator import PedalboardGenerator
from .plugins_config import GUITARIX_PLUGINS, AUDIO_PORTS


class PedalboardConstructorGUI(QMainWindow):
    def __init__(self):
        super().__init__()
        self.generator = PedalboardGenerator()
        self.slot_combos = []
        self.init_ui()
        self.update_json_preview()

    def init_ui(self):
        self.setWindowTitle("Pedalboard Constructor")
        self.setMinimumSize(1000, 800)

        # Main widget
        main_widget = QWidget()
        self.setCentralWidget(main_widget)
        main_layout = QVBoxLayout(main_widget)

        # Title
        title = QLabel("🎸 Linear Pedalboard Constructor")
        title_font = QFont()
        title_font.setPointSize(16)
        title_font.setBold(True)
        title.setFont(title_font)
        title.setAlignment(Qt.AlignCenter)
        main_layout.addWidget(title)

        # Input/Output section
        io_group = self.create_io_section()
        main_layout.addWidget(io_group)

        # Plugin slots section
        slots_group = self.create_slots_section()
        main_layout.addWidget(slots_group)

        # JSON preview section
        json_group = self.create_json_section()
        main_layout.addWidget(json_group)

        # Save button
        save_button = QPushButton("💾 Save Pedalboard to File")
        save_button.clicked.connect(self.save_pedalboard)
        main_layout.addWidget(save_button)

    def create_io_section(self):
        """Creates input/output selection section"""
        group = QGroupBox("Audio Input/Output")
        main_layout = QVBoxLayout()

        # Input/Output
        io_layout = QGridLayout()

        # Input L
        input_l_label = QLabel("Input L:")
        self.input_l_combo = QComboBox()
        self.input_l_combo.addItems(AUDIO_PORTS["inputs"])
        self.input_l_combo.currentTextChanged.connect(self.on_io_changed)
        io_layout.addWidget(input_l_label, 0, 0)
        io_layout.addWidget(self.input_l_combo, 0, 1)

        # Input R with checkbox
        self.input_r_enabled = QCheckBox("Input R:")
        self.input_r_combo = QComboBox()
        self.input_r_combo.addItems(AUDIO_PORTS["inputs"])
        self.input_r_combo.setCurrentIndex(1 if len(AUDIO_PORTS["inputs"]) > 1 else 0)
        self.input_r_combo.currentTextChanged.connect(self.on_io_changed)
        self.input_r_combo.setEnabled(False)
        self.input_r_enabled.toggled.connect(self.on_input_r_toggled)
        io_layout.addWidget(self.input_r_enabled, 1, 0)
        io_layout.addWidget(self.input_r_combo, 1, 1)

        # Output L
        output_l_label = QLabel("Output L:")
        self.output_l_combo = QComboBox()
        self.output_l_combo.addItems(AUDIO_PORTS["outputs"])
        self.output_l_combo.currentTextChanged.connect(self.on_io_changed)
        io_layout.addWidget(output_l_label, 0, 2)
        io_layout.addWidget(self.output_l_combo, 0, 3)

        # Output R with checkbox
        self.output_r_enabled = QCheckBox("Output R:")
        self.output_r_combo = QComboBox()
        self.output_r_combo.addItems(AUDIO_PORTS["outputs"])
        self.output_r_combo.setCurrentIndex(1 if len(AUDIO_PORTS["outputs"]) > 1 else 0)
        self.output_r_combo.currentTextChanged.connect(self.on_io_changed)
        self.output_r_combo.setEnabled(False)
        self.output_r_enabled.toggled.connect(self.on_output_r_toggled)
        io_layout.addWidget(self.output_r_enabled, 1, 2)
        io_layout.addWidget(self.output_r_combo, 1, 3)

        main_layout.addLayout(io_layout)
        group.setLayout(main_layout)
        return group

    def create_slots_section(self):
        """Creates section with 6 plugin slots"""
        group = QGroupBox("Plugin Slots (Linear Chain)")
        layout = QGridLayout()

        # Plugin list for combo boxes
        plugin_list = ["Empty"] + [key for key in GUITARIX_PLUGINS.keys() if key != "Empty"]

        for i in range(6):
            # Slot label
            slot_label = QLabel(f"Slot {i+1}:")
            slot_label.setAlignment(Qt.AlignRight | Qt.AlignVCenter)

            # Plugin selection combo box
            combo = QComboBox()
            combo.addItems([GUITARIX_PLUGINS[key]["name"] for key in plugin_list])
            combo.setCurrentIndex(0)  # Empty by default
            combo.currentIndexChanged.connect(
                lambda idx, slot=i: self.on_slot_changed(slot, idx)
            )
            self.slot_combos.append((combo, plugin_list))

            # Grid placement (2 columns of 3 slots each)
            row = i % 3
            col = (i // 3) * 2
            layout.addWidget(slot_label, row, col)
            layout.addWidget(combo, row, col + 1)

        group.setLayout(layout)
        return group

    def create_json_section(self):
        """Creates JSON preview section"""
        group = QGroupBox("Generated Pedalboard JSON")
        layout = QVBoxLayout()

        self.json_display = QTextEdit()
        self.json_display.setReadOnly(True)
        self.json_display.setFont(QFont("Courier", 10))
        self.json_display.setMinimumHeight(300)

        layout.addWidget(self.json_display)
        group.setLayout(layout)
        return group

    def on_input_r_toggled(self, checked):
        """Handler for Input R enable/disable"""
        self.input_r_combo.setEnabled(checked)
        self.on_io_changed()

    def on_output_r_toggled(self, checked):
        """Handler for Output R enable/disable"""
        self.output_r_combo.setEnabled(checked)
        self.on_io_changed()

    def on_io_changed(self):
        """Handler for input/output changes"""
        # Collect inputs
        inputs = [self.input_l_combo.currentText()]
        if self.input_r_enabled.isChecked():
            inputs.append(self.input_r_combo.currentText())

        # Collect outputs
        outputs = [self.output_l_combo.currentText()]
        if self.output_r_enabled.isChecked():
            outputs.append(self.output_r_combo.currentText())

        # Update generator
        self.generator.set_inputs(inputs)
        self.generator.set_outputs(outputs)
        self.update_json_preview()

    def on_slot_changed(self, slot_num, combo_index):
        """Handler for plugin change in slot"""
        combo, plugin_list = self.slot_combos[slot_num]
        plugin_key = plugin_list[combo_index]
        self.generator.set_slot(slot_num, plugin_key)
        self.update_json_preview()

    def update_json_preview(self):
        """Updates JSON display"""
        json_string = self.generator.get_json_string(indent=2)
        self.json_display.setPlainText(json_string)

    def save_pedalboard(self):
        """Saves pedalboard to file"""
        try:
            filepath = "pedalboard.json"
            self.generator.save_to_file(filepath)
            self.statusBar().showMessage(f"✓ Pedalboard saved to {filepath}", 3000)
        except Exception as e:
            self.statusBar().showMessage(f"✗ Error saving: {str(e)}", 5000)


def main():
    # Set up signal handler for Ctrl+C
    signal.signal(signal.SIGINT, signal.SIG_DFL)

    app = QApplication(sys.argv)

    # Create timer to allow Python to process signals
    # This is needed for Ctrl+C to work properly
    timer = QTimer()
    timer.start(500)  # Check for signals every 500ms
    timer.timeout.connect(lambda: None)  # Do nothing, just allow Python to process signals

    window = PedalboardConstructorGUI()
    window.show()

    sys.exit(app.exec_())


if __name__ == "__main__":
    main()
