import sys
from PyQt6.QtWidgets import (QApplication, QWidget, QPushButton, QVBoxLayout,
                             QHBoxLayout, QLabel, QSpinBox, QDialog, QFrame, QGraphicsDropShadowEffect,
                             QCheckBox)
from PyQt6.QtCore import QTimer, Qt, QRectF, QPropertyAnimation, QEasingCurve, pyqtProperty
from PyQt6.QtGui import QPainter, QPen, QColor, QFont, QLinearGradient

class TimePickerDialog(QDialog):
    def __init__(self, hours, minutes, seconds, parent=None):
        super().__init__(parent)
        self.setWindowTitle("Configurar Tiempo")
        self.setModal(True)
        self.setFixedSize(380, 280)
        self.setStyleSheet("""
            QDialog {
                background: qlineargradient(x1:0, y1:0, x2:1, y2:1,
                    stop:0 rgba(30, 30, 40, 240),
                    stop:1 rgba(50, 30, 60, 240));
                border: 2px solid rgba(255, 215, 0, 0.3);
                border-radius: 20px;
            }
        """)
        
        # Efecto de sombra
        shadow = QGraphicsDropShadowEffect()
        shadow.setBlurRadius(30)
        shadow.setColor(QColor(0, 0, 0, 180))
        shadow.setOffset(0, 5)
        self.setGraphicsEffect(shadow)
        
        layout = QVBoxLayout()
        layout.setSpacing(25)
        layout.setContentsMargins(35, 35, 35, 35)
        
        # Título
        title = QLabel("⏱️ Configurar Tiempo")
        title.setAlignment(Qt.AlignmentFlag.AlignCenter)
        title.setStyleSheet("""
            color: qlineargradient(x1:0, y1:0, x2:1, y2:0,
                stop:0 #FFD700, stop:0.5 #FFA500, stop:1 #FF6B6B);
            font-size: 22px;
            font-weight: bold;
            background: transparent;
        """)
        layout.addWidget(title)
        
        # Spinboxes
        spinbox_layout = QHBoxLayout()
        spinbox_layout.setSpacing(15)
        
        spinbox_style = """
            QSpinBox {
                background: qlineargradient(x1:0, y1:0, x2:0, y2:1,
                    stop:0 rgba(255, 255, 255, 0.1),
                    stop:1 rgba(255, 255, 255, 0.05));
                color: white;
                border: 2px solid rgba(255, 215, 0, 0.3);
                border-radius: 12px;
                padding: 12px;
                font-size: 26px;
                font-weight: bold;
            }
            QSpinBox:focus {
                border: 2px solid rgba(255, 215, 0, 0.6);
                background: qlineargradient(x1:0, y1:0, x2:0, y2:1,
                    stop:0 rgba(255, 215, 0, 0.15),
                    stop:1 rgba(255, 215, 0, 0.08));
            }
            QSpinBox::up-button, QSpinBox::down-button {
                width: 28px;
                background: rgba(255, 215, 0, 0.2);
                border-radius: 6px;
                margin: 2px;
            }
            QSpinBox::up-button:hover, QSpinBox::down-button:hover {
                background: rgba(255, 215, 0, 0.4);
            }
            QSpinBox::up-arrow {
                image: url(data:image/svg+xml,%3Csvg%20xmlns='http://www.w3.org/2000/svg'%20width='12'%20height='12'%20viewBox='0%200%2012%2012'%3E%3Cpath%20fill='%23FFD700'%20d='M11%205H7V1H5v4H1v2h4v4h2V7h4z'/%3E%3C/svg%3E);
            }
            QSpinBox::down-arrow {
                image: url(data:image/svg+xml,%3Csvg%20xmlns='http://www.w3.org/2000/svg'%20width='12'%20height='12'%20viewBox='0%200%2012%2012'%3E%3Cpath%20fill='%23FFD700'%20d='M11%205H1v2h10z'/%3E%3C/svg%3E);
            }
        """
        
        # Horas
        hours_container = QVBoxLayout()
        hours_label = QLabel("Horas")
        hours_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        hours_label.setStyleSheet("color: rgba(255, 255, 255, 0.6); font-size: 13px; background: transparent;")
        self.hours_spin = QSpinBox()
        self.hours_spin.setRange(0, 23)
        self.hours_spin.setValue(hours)
        self.hours_spin.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.hours_spin.setStyleSheet(spinbox_style)
        hours_container.addWidget(hours_label)
        hours_container.addWidget(self.hours_spin)
        
        # Minutos
        minutes_container = QVBoxLayout()
        minutes_label = QLabel("Minutos")
        minutes_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        minutes_label.setStyleSheet("color: rgba(255, 255, 255, 0.6); font-size: 13px; background: transparent;")
        self.minutes_spin = QSpinBox()
        self.minutes_spin.setRange(0, 59)
        self.minutes_spin.setValue(minutes)
        self.minutes_spin.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.minutes_spin.setStyleSheet(spinbox_style)
        minutes_container.addWidget(minutes_label)
        minutes_container.addWidget(self.minutes_spin)
        
        # Segundos
        seconds_container = QVBoxLayout()
        seconds_label = QLabel("Segundos")
        seconds_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        seconds_label.setStyleSheet("color: rgba(255, 255, 255, 0.6); font-size: 13px; background: transparent;")
        self.seconds_spin = QSpinBox()
        self.seconds_spin.setRange(0, 59)
        self.seconds_spin.setValue(seconds)
        self.seconds_spin.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.seconds_spin.setStyleSheet(spinbox_style)
        seconds_container.addWidget(seconds_label)
        seconds_container.addWidget(self.seconds_spin)
        
        spinbox_layout.addLayout(hours_container)
        spinbox_layout.addLayout(minutes_container)
        spinbox_layout.addLayout(seconds_container)
        
        layout.addLayout(spinbox_layout)
        
        # Botones
        button_layout = QHBoxLayout()
        button_layout.setSpacing(15)
        
        cancel_btn = QPushButton("Cancelar")
        cancel_btn.setStyleSheet("""
            QPushButton {
                background: qlineargradient(x1:0, y1:0, x2:0, y2:1,
                    stop:0 rgba(100, 100, 100, 0.3),
                    stop:1 rgba(70, 70, 70, 0.3));
                color: white;
                border: 2px solid rgba(255, 255, 255, 0.1);
                border-radius: 10px;
                padding: 14px 30px;
                font-size: 14px;
                font-weight: bold;
            }
            QPushButton:hover {
                background: qlineargradient(x1:0, y1:0, x2:0, y2:1,
                    stop:0 rgba(120, 120, 120, 0.4),
                    stop:1 rgba(90, 90, 90, 0.4));
                border: 2px solid rgba(255, 255, 255, 0.2);
            }
        """)
        cancel_btn.clicked.connect(self.reject)
        
        ok_btn = QPushButton("Aceptar")
        ok_btn.setStyleSheet("""
            QPushButton {
                background: qlineargradient(x1:0, y1:0, x2:1, y2:1,
                    stop:0 rgba(255, 215, 0, 0.8),
                    stop:1 rgba(255, 165, 0, 0.8));
                color: #1a1a1a;
                border: 2px solid rgba(255, 255, 255, 0.3);
                border-radius: 10px;
                padding: 14px 30px;
                font-size: 14px;
                font-weight: bold;
            }
            QPushButton:hover {
                background: qlineargradient(x1:0, y1:0, x2:1, y2:1,
                    stop:0 rgba(255, 215, 0, 1),
                    stop:1 rgba(255, 165, 0, 1));
                border: 2px solid rgba(255, 255, 255, 0.5);
            }
        """)
        ok_btn.clicked.connect(self.accept)
        
        button_layout.addWidget(cancel_btn)
        button_layout.addWidget(ok_btn)
        
        layout.addLayout(button_layout)
        self.setLayout(layout)
    
    def get_time(self):
        hours = self.hours_spin.value()
        minutes = self.minutes_spin.value()
        seconds = self.seconds_spin.value()
        return hours * 3600 + minutes * 60 + seconds

class CompletionOverlay(QWidget):
    def __init__(self, parent=None):
        super().__init__(parent)
        self.setStyleSheet("background-color: rgba(20, 20, 25, 250);")
        
        layout = QVBoxLayout()
        layout.setAlignment(Qt.AlignmentFlag.AlignCenter)
        
        # Container con glassmorphism
        container = QFrame()
        container.setStyleSheet("""
            QFrame {
                background: qlineargradient(x1:0, y1:0, x2:1, y2:1,
                    stop:0 rgba(255, 100, 100, 0.3),
                    stop:0.5 rgba(255, 215, 0, 0.3),
                    stop:1 rgba(100, 200, 255, 0.3));
                border: 2px solid rgba(255, 255, 255, 0.2);
                border-radius: 25px;
            }
        """)
        
        container_layout = QVBoxLayout()
        container_layout.setContentsMargins(50, 40, 50, 40)
        container_layout.setSpacing(20)
        
        # Emoji grande
        self.emoji_label = QLabel("⏰")
        self.emoji_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.emoji_label.setStyleSheet("font-size: 90px; background: transparent;")
        
        # Texto con gradiente
        self.text_label = QLabel("¡Tiempo Completado!")
        self.text_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.text_label.setStyleSheet("""
            color: qlineargradient(x1:0, y1:0, x2:1, y2:0,
                stop:0 #FFD700, stop:0.5 #FFA500, stop:1 #FF6B6B);
            font-size: 34px;
            font-weight: bold;
            background: transparent;
        """)
        
        # Instrucción
        self.instruction_label = QLabel("Presiona ENTER para reiniciar")
        self.instruction_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.instruction_label.setStyleSheet("""
            color: rgba(255, 255, 255, 0.9);
            font-size: 17px;
            background: transparent;
            margin-top: 15px;
        """)
        
        container_layout.addWidget(self.emoji_label)
        container_layout.addWidget(self.text_label)
        container_layout.addWidget(self.instruction_label)
        container.setLayout(container_layout)
        
        layout.addWidget(container)
        self.setLayout(layout)
        self.hide()

    def set_message(self, emoji, text, instruction):
        self.emoji_label.setText(emoji)
        self.text_label.setText(text)
        self.instruction_label.setText(instruction)

class ExerciseConfigDialog(QDialog):
    def __init__(self, enabled, exercise_seconds, rest_seconds, total_sets, parent=None):
        super().__init__(parent)
        self.setWindowTitle("Modo Ejercicio")
        self.setModal(True)
        self.setFixedSize(480, 320)
        self.setStyleSheet("""
            QDialog {
                background: qlineargradient(x1:0, y1:0, x2:1, y2:1,
                    stop:0 rgba(30, 30, 40, 240),
                    stop:1 rgba(50, 30, 60, 240));
                border: 2px solid rgba(255, 215, 0, 0.3);
                border-radius: 20px;
            }
        """)
        shadow = QGraphicsDropShadowEffect()
        shadow.setBlurRadius(30)
        shadow.setColor(QColor(0, 0, 0, 180))
        shadow.setOffset(0, 5)
        self.setGraphicsEffect(shadow)

        layout = QVBoxLayout()
        layout.setSpacing(20)
        layout.setContentsMargins(35, 30, 35, 30)

        title = QLabel("🏋️ Modo Ejercicio")
        title.setAlignment(Qt.AlignmentFlag.AlignCenter)
        title.setStyleSheet("""
            color: qlineargradient(x1:0, y1:0, x2:1, y2:0,
                stop:0 #FFD700, stop:0.5 #FFA500, stop:1 #FF6B6B);
            font-size: 22px;
            font-weight: bold;
            background: transparent;
        """)
        layout.addWidget(title)

        self.enable_checkbox = QCheckBox("Activar modo ejercicio")
        self.enable_checkbox.setChecked(enabled)
        self.enable_checkbox.setStyleSheet("""
            QCheckBox {
                color: white;
                font-size: 15px;
                spacing: 10px;
            }
            QCheckBox::indicator {
                width: 20px;
                height: 20px;
                border-radius: 6px;
                background: rgba(255, 255, 255, 0.1);
                border: 2px solid rgba(255, 215, 0, 0.4);
            }
            QCheckBox::indicator:checked {
                background: qlineargradient(x1:0, y1:0, x2:1, y2:1,
                    stop:0 rgba(255, 215, 0, 0.9),
                    stop:1 rgba(255, 165, 0, 0.9));
                border: 2px solid rgba(255, 255, 255, 0.5);
            }
        """)
        layout.addWidget(self.enable_checkbox)

        spinbox_style = """
            QSpinBox {
                background: qlineargradient(x1:0, y1:0, x2:0, y2:1,
                    stop:0 rgba(255, 255, 255, 0.1),
                    stop:1 rgba(255, 255, 255, 0.05));
                color: white;
                border: 2px solid rgba(255, 215, 0, 0.3);
                border-radius: 12px;
                padding: 10px;
                font-size: 22px;
                font-weight: bold;
            }
            QSpinBox:focus {
                border: 2px solid rgba(255, 215, 0, 0.6);
                background: qlineargradient(x1:0, y1:0, x2:0, y2:1,
                    stop:0 rgba(255, 215, 0, 0.15),
                    stop:1 rgba(255, 215, 0, 0.08));
            }
            QSpinBox::up-button, QSpinBox::down-button {
                width: 26px;
                background: rgba(255, 215, 0, 0.2);
                border-radius: 6px;
                margin: 2px;
            }
            QSpinBox::up-button:hover, QSpinBox::down-button:hover {
                background: rgba(255, 215, 0, 0.4);
            }
            QSpinBox::up-arrow {
                image: url(data:image/svg+xml,%3Csvg%20xmlns='http://www.w3.org/2000/svg'%20width='12'%20height='12'%20viewBox='0%200%2012%2012'%3E%3Cpath%20fill='%23FFD700'%20d='M11%205H7V1H5v4H1v2h4v4h2V7h4z'/%3E%3C/svg%3E);
            }
            QSpinBox::down-arrow {
                image: url(data:image/svg+xml,%3Csvg%20xmlns='http://www.w3.org/2000/svg'%20width='12'%20height='12'%20viewBox='0%200%2012%2012'%3E%3Cpath%20fill='%23FFD700'%20d='M11%205H1v2h10z'/%3E%3C/svg%3E);
            }
        """

        settings_layout = QHBoxLayout()
        settings_layout.setSpacing(15)

        # Ejercicio
        exercise_container = QVBoxLayout()
        exercise_label = QLabel("Ejercicio (segundos)")
        exercise_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        exercise_label.setStyleSheet("color: rgba(255, 255, 255, 0.6); font-size: 13px; background: transparent;")
        self.exercise_spin = QSpinBox()
        self.exercise_spin.setRange(1, 3600)
        self.exercise_spin.setValue(exercise_seconds)
        self.exercise_spin.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.exercise_spin.setStyleSheet(spinbox_style)
        exercise_container.addWidget(exercise_label)
        exercise_container.addWidget(self.exercise_spin)

        # Descanso
        rest_container = QVBoxLayout()
        rest_label = QLabel("Descanso (segundos)")
        rest_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        rest_label.setStyleSheet("color: rgba(255, 255, 255, 0.6); font-size: 13px; background: transparent;")
        self.rest_spin = QSpinBox()
        self.rest_spin.setRange(0, 3600)
        self.rest_spin.setValue(rest_seconds)
        self.rest_spin.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.rest_spin.setStyleSheet(spinbox_style)
        rest_container.addWidget(rest_label)
        rest_container.addWidget(self.rest_spin)

        # Series
        sets_container = QVBoxLayout()
        sets_label = QLabel("Series")
        sets_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        sets_label.setStyleSheet("color: rgba(255, 255, 255, 0.6); font-size: 13px; background: transparent;")
        self.sets_spin = QSpinBox()
        self.sets_spin.setRange(1, 50)
        self.sets_spin.setValue(total_sets)
        self.sets_spin.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.sets_spin.setStyleSheet(spinbox_style)
        sets_container.addWidget(sets_label)
        sets_container.addWidget(self.sets_spin)

        settings_layout.addLayout(exercise_container)
        settings_layout.addLayout(rest_container)
        settings_layout.addLayout(sets_container)

        layout.addLayout(settings_layout)

        button_layout = QHBoxLayout()
        button_layout.setSpacing(15)

        cancel_btn = QPushButton("Cancelar")
        cancel_btn.setStyleSheet("""
            QPushButton {
                background: qlineargradient(x1:0, y1:0, x2:0, y2:1,
                    stop:0 rgba(100, 100, 100, 0.3),
                    stop:1 rgba(70, 70, 70, 0.3));
                color: white;
                border: 2px solid rgba(255, 255, 255, 0.1);
                border-radius: 10px;
                padding: 12px 24px;
                font-size: 14px;
                font-weight: bold;
            }
            QPushButton:hover {
                background: qlineargradient(x1:0, y1:0, x2:0, y2:1,
                    stop:0 rgba(120, 120, 120, 0.4),
                    stop:1 rgba(90, 90, 90, 0.4));
                border: 2px solid rgba(255, 255, 255, 0.2);
            }
        """)
        cancel_btn.clicked.connect(self.reject)

        ok_btn = QPushButton("Guardar")
        ok_btn.setStyleSheet("""
            QPushButton {
                background: qlineargradient(x1:0, y1:0, x2:1, y2:1,
                    stop:0 rgba(255, 215, 0, 0.8),
                    stop:1 rgba(255, 165, 0, 0.8));
                color: #1a1a1a;
                border: 2px solid rgba(255, 255, 255, 0.3);
                border-radius: 10px;
                padding: 12px 24px;
                font-size: 14px;
                font-weight: bold;
            }
            QPushButton:hover {
                background: qlineargradient(x1:0, y1:0, x2:1, y2:1,
                    stop:0 rgba(255, 215, 0, 1),
                    stop:1 rgba(255, 165, 0, 1));
                border: 2px solid rgba(255, 255, 255, 0.5);
            }
        """)
        ok_btn.clicked.connect(self.accept)

        button_layout.addWidget(cancel_btn)
        button_layout.addWidget(ok_btn)
        layout.addLayout(button_layout)
        self.setLayout(layout)

    def get_settings(self):
        return {
            "enabled": self.enable_checkbox.isChecked(),
            "exercise_seconds": self.exercise_spin.value(),
            "rest_seconds": self.rest_spin.value(),
            "total_sets": self.sets_spin.value()
        }

class CircularTimer(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Temporizador Circular")
        self.setFixedSize(350, 400)
        self.setStyleSheet("""
            background: qlineargradient(x1:0, y1:0, x2:1, y2:1,
                stop:0 rgba(20, 20, 30, 255),
                stop:0.5 rgba(30, 20, 40, 255),
                stop:1 rgba(20, 30, 40, 255));
        """)
        
        # Variables del temporizador
        self.total_time = 60
        self.remaining_time = self.total_time
        self.is_running = False
        self.completed = False
        self.exercise_mode_enabled = False
        self.exercise_duration = 30
        self.rest_duration = 15
        self.total_sets = 4
        self.current_set = 1
        self.is_rest_phase = False
        self.phase_started = False
        
        # Timer
        self.timer = QTimer()
        self.timer.timeout.connect(self.update_timer)
        
        # Overlay de completado
        self.overlay = CompletionOverlay(self)
        self.overlay.setGeometry(0, 0, 350, 400)
        
        # Layout principal
        main_layout = QVBoxLayout()
        main_layout.setContentsMargins(25, 25, 25, 25)
        main_layout.setSpacing(25)

        # Barra superior con ajustes
        top_layout = QHBoxLayout()
        top_layout.addStretch()
        self.settings_button = QPushButton("⚙️")
        self.settings_button.setFixedSize(40, 40)
        self.settings_button.setStyleSheet("""
            QPushButton {
                background: rgba(255, 255, 255, 0.08);
                color: white;
                border: 2px solid rgba(255, 255, 255, 0.15);
                border-radius: 20px;
                font-size: 18px;
            }
            QPushButton:hover {
                background: rgba(255, 255, 255, 0.15);
                border: 2px solid rgba(255, 215, 0, 0.4);
            }
        """)
        self.settings_button.clicked.connect(self.open_settings)
        top_layout.addWidget(self.settings_button)
        
        # Label para el tiempo (clickable)
        self.time_label = QLabel(self.format_time(self.remaining_time))
        self.time_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.time_label.setStyleSheet("""
            color: qlineargradient(x1:0, y1:0, x2:1, y2:0,
                stop:0 #FFD700, stop:0.5 #FFA500, stop:1 #FF6B6B);
            background: transparent;
            cursor: pointer;
        """)
        self.time_label.mousePressEvent = self.open_time_picker
        font = QFont("Arial", 42, QFont.Weight.Bold)
        self.time_label.setFont(font)

        self.phase_label = QLabel("Temporizador")
        self.phase_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.phase_label.setStyleSheet("""
            color: rgba(255, 255, 255, 0.7);
            font-size: 14px;
            background: transparent;
        """)
        
        # Botones
        button_layout = QHBoxLayout()
        
        self.play_button = QPushButton("▶")
        self.play_button.setFixedSize(60, 60)
        self.play_button.setStyleSheet("""
            QPushButton {
                background: qlineargradient(x1:0, y1:0, x2:1, y2:1,
                    stop:0 rgba(255, 107, 107, 0.8),
                    stop:1 rgba(255, 82, 82, 0.8));
                color: white;
                border: 2px solid rgba(255, 255, 255, 0.2);
                border-radius: 30px;
                font-size: 22px;
            }
            QPushButton:hover {
                background: qlineargradient(x1:0, y1:0, x2:1, y2:1,
                    stop:0 rgba(255, 107, 107, 1),
                    stop:1 rgba(255, 82, 82, 1));
                border: 2px solid rgba(255, 255, 255, 0.3);
            }
        """)
        self.play_button.clicked.connect(self.toggle_timer)
        
        # Sombra para play button
        play_shadow = QGraphicsDropShadowEffect()
        play_shadow.setBlurRadius(20)
        play_shadow.setColor(QColor(255, 107, 107, 150))
        play_shadow.setOffset(0, 3)
        self.play_button.setGraphicsEffect(play_shadow)
        
        self.reset_button = QPushButton("↻")
        self.reset_button.setFixedSize(60, 60)
        self.reset_button.setStyleSheet("""
            QPushButton {
                background: qlineargradient(x1:0, y1:0, x2:0, y2:1,
                    stop:0 rgba(150, 150, 150, 0.3),
                    stop:1 rgba(100, 100, 100, 0.3));
                color: white;
                border: 2px solid rgba(255, 255, 255, 0.2);
                border-radius: 30px;
                font-size: 26px;
            }
            QPushButton:hover {
                background: qlineargradient(x1:0, y1:0, x2:0, y2:1,
                    stop:0 rgba(170, 170, 170, 0.4),
                    stop:1 rgba(120, 120, 120, 0.4));
                border: 2px solid rgba(255, 255, 255, 0.3);
            }
        """)
        self.reset_button.clicked.connect(self.reset_timer)
        
        button_layout.addStretch()
        button_layout.addWidget(self.play_button)
        button_layout.addSpacing(15)
        button_layout.addWidget(self.reset_button)
        button_layout.addStretch()
        
        main_layout.addLayout(top_layout)
        main_layout.addStretch()
        main_layout.addWidget(self.time_label)
        main_layout.addWidget(self.phase_label)
        main_layout.addSpacing(15)
        main_layout.addLayout(button_layout)
        main_layout.addStretch()
        
        self.setLayout(main_layout)
        self.setup_audio()
    
    def setup_audio(self):
        pass
    
    def play_beep_pattern(self, count, interval_ms=140):
        try:
            for index in range(count):
                QTimer.singleShot(index * interval_ms, QApplication.beep)
        except:
            pass

    def play_start_sound(self):
        self.play_beep_pattern(1)

    def play_phase_end_sound(self):
        self.play_beep_pattern(2)

    def play_session_complete_sound(self):
        self.play_beep_pattern(3)
    
    def format_time(self, total_seconds):
        hours = total_seconds // 3600
        minutes = (total_seconds % 3600) // 60
        seconds = total_seconds % 60
        
        if hours > 0:
            return f"{hours:02d}:{minutes:02d}:{seconds:02d}"
        else:
            return f"{minutes:02d}:{seconds:02d}"
    
    def open_time_picker(self, event):
        if self.is_running:
            return
        if self.exercise_mode_enabled:
            return
        
        hours = self.total_time // 3600
        minutes = (self.total_time % 3600) // 60
        seconds = self.total_time % 60
        
        dialog = TimePickerDialog(hours, minutes, seconds, self)
        if dialog.exec() == QDialog.DialogCode.Accepted:
            new_time = dialog.get_time()
            if new_time > 0:
                self.total_time = new_time
                self.remaining_time = self.total_time
                self.time_label.setText(self.format_time(self.remaining_time))
                self.update()
    
    def toggle_timer(self):
        if self.completed:
            return
            
        if self.is_running:
            self.timer.stop()
            self.is_running = False
            self.play_button.setText("▶")
            self.play_button.setStyleSheet("""
                QPushButton {
                    background: qlineargradient(x1:0, y1:0, x2:1, y2:1,
                        stop:0 rgba(255, 107, 107, 0.8),
                        stop:1 rgba(255, 82, 82, 0.8));
                    color: white;
                    border: 2px solid rgba(255, 255, 255, 0.2);
                    border-radius: 30px;
                    font-size: 22px;
                }
                QPushButton:hover {
                    background: qlineargradient(x1:0, y1:0, x2:1, y2:1,
                        stop:0 rgba(255, 107, 107, 1),
                        stop:1 rgba(255, 82, 82, 1));
                    border: 2px solid rgba(255, 255, 255, 0.3);
                }
            """)
        else:
            if self.remaining_time > 0:
                if self.exercise_mode_enabled and not self.phase_started:
                    self.play_start_sound()
                    self.phase_started = True
                self.timer.start(1000)
                self.is_running = True
                self.play_button.setText("⏸")
                self.play_button.setStyleSheet("""
                    QPushButton {
                        background: qlineargradient(x1:0, y1:0, x2:1, y2:1,
                            stop:0 rgba(76, 175, 80, 0.8),
                            stop:1 rgba(69, 160, 73, 0.8));
                        color: white;
                        border: 2px solid rgba(255, 255, 255, 0.2);
                        border-radius: 30px;
                        font-size: 22px;
                    }
                    QPushButton:hover {
                        background: qlineargradient(x1:0, y1:0, x2:1, y2:1,
                            stop:0 rgba(76, 175, 80, 1),
                            stop:1 rgba(69, 160, 73, 1));
                        border: 2px solid rgba(255, 255, 255, 0.3);
                    }
                """)
    
    def update_timer(self):
        self.remaining_time = max(0, self.remaining_time - 1)
        self.time_label.setText(self.format_time(self.remaining_time))
        self.update()
        
        if self.remaining_time <= 0:
            if self.exercise_mode_enabled:
                self.handle_exercise_phase_completion()
            else:
                self.timer.stop()
                self.is_running = False
                self.completed = True
                self.show_completion()
    
    def show_completion(self, session_complete=False):
        if not session_complete:
            self.overlay.set_message("⏰", "¡Tiempo Completado!", "Presiona ENTER para reiniciar")
        self.play_session_complete_sound()
        self.overlay.show()
        self.overlay.raise_()

    def show_session_completion(self):
        self.overlay.set_message("💪", "¡Sesión Completada!", "Presiona ENTER para reiniciar sesión")
        self.show_completion(session_complete=True)
    
    def reset_timer(self):
        self.timer.stop()
        self.is_running = False
        self.completed = False
        if self.exercise_mode_enabled:
            self.reset_exercise_state()
        else:
            self.remaining_time = self.total_time
        self.time_label.setText(self.format_time(self.remaining_time))
        self.play_button.setText("▶")
        self.play_button.setStyleSheet("""
            QPushButton {
                background: qlineargradient(x1:0, y1:0, x2:1, y2:1,
                    stop:0 rgba(255, 107, 107, 0.8),
                    stop:1 rgba(255, 82, 82, 0.8));
                color: white;
                border: 2px solid rgba(255, 255, 255, 0.2);
                border-radius: 30px;
                font-size: 22px;
            }
            QPushButton:hover {
                background: qlineargradient(x1:0, y1:0, x2:1, y2:1,
                    stop:0 rgba(255, 107, 107, 1),
                    stop:1 rgba(255, 82, 82, 1));
                border: 2px solid rgba(255, 255, 255, 0.3);
            }
        """)
        self.overlay.hide()
        self.update()

    def start_new_countdown(self):
        """Inicia una nueva cuenta regresiva automáticamente"""
        self.timer.stop()
        self.is_running = False
        self.completed = False
        if self.exercise_mode_enabled:
            self.reset_exercise_state()
        else:
            self.remaining_time = self.total_time
        self.time_label.setText(self.format_time(self.remaining_time))
        self.overlay.hide()
        self.update()
        
        # Iniciar automáticamente
        if self.exercise_mode_enabled:
            self.phase_started = True
            self.play_start_sound()
        self.timer.start(1000)
        self.is_running = True
        self.play_button.setText("⏸")
        self.play_button.setStyleSheet("""
            QPushButton {
                background: qlineargradient(x1:0, y1:0, x2:1, y2:1,
                    stop:0 rgba(76, 175, 80, 0.8),
                    stop:1 rgba(69, 160, 73, 0.8));
                color: white;
                border: 2px solid rgba(255, 255, 255, 0.2);
                border-radius: 30px;
                font-size: 22px;
            }
            QPushButton:hover {
                background: qlineargradient(x1:0, y1:0, x2:1, y2:1,
                    stop:0 rgba(76, 175, 80, 1),
                    stop:1 rgba(69, 160, 73, 1));
                border: 2px solid rgba(255, 255, 255, 0.3);
            }
        """)
    
    def keyPressEvent(self, event):
        if event.key() == Qt.Key.Key_Return or event.key() == Qt.Key.Key_Enter:
            if self.completed:
                self.start_new_countdown()
        elif event.key() == Qt.Key.Key_Space:
            self.toggle_timer()

    def open_settings(self):
        if self.is_running:
            return
        dialog = ExerciseConfigDialog(
            self.exercise_mode_enabled,
            self.exercise_duration,
            self.rest_duration,
            self.total_sets,
            self
        )
        if dialog.exec() == QDialog.DialogCode.Accepted:
            settings = dialog.get_settings()
            self.exercise_mode_enabled = settings["enabled"]
            self.exercise_duration = settings["exercise_seconds"]
            self.rest_duration = settings["rest_seconds"]
            self.total_sets = settings["total_sets"]
            self.apply_mode_settings()

    def apply_mode_settings(self):
        self.completed = False
        self.overlay.hide()
        self.timer.stop()
        self.is_running = False
        if self.exercise_mode_enabled:
            self.reset_exercise_state()
            self.phase_label.setText(self.get_phase_label())
        else:
            self.phase_label.setText("Temporizador")
            self.total_time = max(self.total_time, 1)
            self.remaining_time = min(self.remaining_time, self.total_time)
        self.time_label.setText(self.format_time(self.remaining_time))
        self.update()

    def reset_exercise_state(self):
        self.current_set = 1
        self.is_rest_phase = False
        self.phase_started = False
        self.total_time = self.exercise_duration
        self.remaining_time = self.total_time
        self.phase_label.setText(self.get_phase_label())

    def get_phase_label(self):
        if self.is_rest_phase:
            phase = "Descanso"
        else:
            phase = "Ejercicio"
        return f"Modo ejercicio · Serie {self.current_set}/{self.total_sets} · {phase}"

    def start_exercise_phase(self):
        self.timer.stop()
        self.is_running = False
        self.is_rest_phase = False
        self.phase_started = True
        self.total_time = self.exercise_duration
        self.remaining_time = self.total_time
        self.time_label.setText(self.format_time(self.remaining_time))
        self.phase_label.setText(self.get_phase_label())
        self.overlay.hide()
        self.update()
        self.play_start_sound()
        self.timer.start(1000)
        self.is_running = True
        self.play_button.setText("⏸")

    def start_rest_phase(self):
        self.timer.stop()
        self.is_running = False
        self.is_rest_phase = True
        self.phase_started = True
        self.total_time = self.rest_duration
        self.remaining_time = self.total_time
        self.time_label.setText(self.format_time(self.remaining_time))
        self.phase_label.setText(self.get_phase_label())
        self.overlay.hide()
        self.update()
        self.play_start_sound()
        self.timer.start(1000)
        self.is_running = True
        self.play_button.setText("⏸")

    def handle_exercise_phase_completion(self):
        self.timer.stop()
        self.is_running = False
        self.phase_started = False
        self.play_phase_end_sound()

        if self.is_rest_phase:
            self.current_set += 1
            self.is_rest_phase = False
            if self.current_set > self.total_sets:
                self.completed = True
                self.show_session_completion()
                return
            self.start_exercise_phase()
            return

        if self.current_set >= self.total_sets:
            self.completed = True
            self.show_session_completion()
            return

        if self.rest_duration > 0:
            self.start_rest_phase()
        else:
            self.current_set += 1
            self.start_exercise_phase()
    
    def paintEvent(self, event):
        painter = QPainter(self)
        painter.setRenderHint(QPainter.RenderHint.Antialiasing)
        
        width = self.width()
        height = self.height()
        side = min(width, height) - 50
        center_x = width / 2
        center_y = height / 2 - 20
        
        rect = QRectF(center_x - side/2, center_y - side/2, side, side)
        
        # Círculo de fondo con glassmorphism
        pen = QPen(QColor(100, 100, 120, 80), 10)
        pen.setCapStyle(Qt.PenCapStyle.RoundCap)
        painter.setPen(pen)
        painter.drawArc(rect, 90 * 16, -360 * 16)
        
        # Círculo de progreso con gradiente
        if self.total_time > 0:
            progress = (self.total_time - self.remaining_time) / self.total_time
            angle = int(progress * 360 * 16)
            
            # Crear gradiente para el círculo de progreso
            gradient = QLinearGradient(rect.left(), rect.top(), rect.right(), rect.bottom())
            gradient.setColorAt(0, QColor(255, 215, 0))
            gradient.setColorAt(0.5, QColor(255, 165, 0))
            gradient.setColorAt(1, QColor(255, 107, 107))
            
            pen = QPen(gradient, 10)
            pen.setCapStyle(Qt.PenCapStyle.RoundCap)
            painter.setPen(pen)
            painter.drawArc(rect, 90 * 16, -angle)

def main():
    app = QApplication(sys.argv)
    window = CircularTimer()
    window.show()
    sys.exit(app.exec())

if __name__ == "__main__":
    main()
