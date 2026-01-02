import sys
from PyQt6.QtWidgets import (QApplication, QWidget, QPushButton, QVBoxLayout, 
                             QHBoxLayout, QLabel, QSpinBox, QDialog, QFrame, QGraphicsDropShadowEffect)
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
                image: none;
                border-left: 6px solid transparent;
                border-right: 6px solid transparent;
                border-bottom: 9px solid #FFD700;
                width: 0px;
                height: 0px;
            }
            QSpinBox::down-arrow {
                image: none;
                border-left: 6px solid transparent;
                border-right: 6px solid transparent;
                border-top: 9px solid #FFD700;
                width: 0px;
                height: 0px;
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
        emoji_label = QLabel("⏰")
        emoji_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        emoji_label.setStyleSheet("font-size: 90px; background: transparent;")
        
        # Texto con gradiente
        text_label = QLabel("¡Tiempo Completado!")
        text_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        text_label.setStyleSheet("""
            color: qlineargradient(x1:0, y1:0, x2:1, y2:0,
                stop:0 #FFD700, stop:0.5 #FFA500, stop:1 #FF6B6B);
            font-size: 34px;
            font-weight: bold;
            background: transparent;
        """)
        
        # Instrucción
        instruction_label = QLabel("Presiona ENTER para reiniciar")
        instruction_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        instruction_label.setStyleSheet("""
            color: rgba(255, 255, 255, 0.9);
            font-size: 17px;
            background: transparent;
            margin-top: 15px;
        """)
        
        container_layout.addWidget(emoji_label)
        container_layout.addWidget(text_label)
        container_layout.addWidget(instruction_label)
        container.setLayout(container_layout)
        
        layout.addWidget(container)
        self.setLayout(layout)
        self.hide()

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
        
        main_layout.addStretch()
        main_layout.addWidget(self.time_label)
        main_layout.addSpacing(15)
        main_layout.addLayout(button_layout)
        main_layout.addStretch()
        
        self.setLayout(main_layout)
        self.setup_audio()
    
    def setup_audio(self):
        pass
    
    def play_completion_sound(self):
        try:
            QApplication.beep()
        except:
            pass
    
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
        self.remaining_time -= 1
        self.time_label.setText(self.format_time(self.remaining_time))
        self.update()
        
        if self.remaining_time <= 0:
            self.timer.stop()
            self.is_running = False
            self.completed = True
            self.show_completion()
    
    def show_completion(self):
        self.play_completion_sound()
        self.overlay.show()
        self.overlay.raise_()
    
    def reset_timer(self):
        self.timer.stop()
        self.is_running = False
        self.completed = False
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
        self.remaining_time = self.total_time
        self.time_label.setText(self.format_time(self.remaining_time))
        self.overlay.hide()
        self.update()
        
        # Iniciar automáticamente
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