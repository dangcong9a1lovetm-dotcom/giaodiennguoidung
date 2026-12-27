
import sys
import threading
import pyqtgraph as pg
from PyQt5 import QtCore, QtGui, QtWidgets
import image
from firebase import FirebaseDeviceClient, FirebasePollThread

FIREBASE_URL = "https://cong-9592d-default-rtdb.asia-southeast1.firebasedatabase.app"


def button_style(bg, fg, border, hover, extra=""):
    return (
        f"QPushButton {{ background-color: {bg}; color: {fg}; {extra}"
        f"border: 1px solid {border}; border-radius: 5px; }}"
        f"QPushButton:hover {{ background-color: {hover}; }}"
    )


BOLD = "font-weight: bold; "
STYLE_BTN_ON = button_style("#22c55e", "#ffffff", "#16a34a", "#16a34a", BOLD)
STYLE_BTN_OFF = button_style("#ef4444", "#ffffff", "#dc2626", "#dc2626", BOLD)
STYLE_BTN_IDLE = button_style("#f1f5f9", "#334155", "#cbd5e1", "#e2e8f0")




class Ui_MainWindow(object):
    def setupUi(self, MainWindow):
        MainWindow.setObjectName("MainWindow")
        MainWindow.resize(800, 600)
        self.centralwidget = QtWidgets.QWidget(MainWindow)
        self.centralwidget.setObjectName("centralwidget")
        self.label = QtWidgets.QLabel(self.centralwidget)
        self.label.setEnabled(True)
        self.label.setGeometry(QtCore.QRect(170, 0, 471, 111))
        font = QtGui.QFont()
        font.setPointSize(14)
        font.setBold(True)
        font.setWeight(75)
        self.label.setFont(font)
        self.label.setWordWrap(False)
        self.label.setObjectName("label")
        self.label_2 = QtWidgets.QLabel(self.centralwidget)
        self.label_2.setGeometry(QtCore.QRect(20, 70, 171, 41))
        font = QtGui.QFont()
        font.setPointSize(11)
        font.setBold(False)
        font.setWeight(50)
        self.label_2.setFont(font)
        self.label_2.setObjectName("label_2")
        self.pushButton = QtWidgets.QPushButton(self.centralwidget)
        self.pushButton.setGeometry(QtCore.QRect(0, 260, 93, 28))
        self.pushButton.setObjectName("pushButton")
        self.pushButton_2 = QtWidgets.QPushButton(self.centralwidget)
        self.pushButton_2.setGeometry(QtCore.QRect(110, 260, 93, 28))
        self.pushButton_2.setObjectName("pushButton_2")
        self.label_3 = QtWidgets.QLabel(self.centralwidget)
        self.label_3.setGeometry(QtCore.QRect(40, 230, 121, 16))
        self.label_3.setObjectName("label_3")
        self.label_4 = QtWidgets.QLabel(self.centralwidget)
        self.label_4.setGeometry(QtCore.QRect(30, 100, 151, 131))
        self.label_4.setText("")
        self.label_4.setPixmap(QtGui.QPixmap(":/image/dentat.png"))
        self.label_4.setOpenExternalLinks(False)
        self.label_4.setObjectName("label_4")
        self.label_5 = QtWidgets.QLabel(self.centralwidget)
        self.label_5.setGeometry(QtCore.QRect(630, 80, 91, 21))
        font = QtGui.QFont()
        font.setPointSize(11)
        self.label_5.setFont(font)
        self.label_5.setObjectName("label_5")
        self.pushButton_3 = QtWidgets.QPushButton(self.centralwidget)
        self.pushButton_3.setGeometry(QtCore.QRect(690, 260, 93, 28))
        self.pushButton_3.setObjectName("pushButton_3")
        self.pushButton_4 = QtWidgets.QPushButton(self.centralwidget)
        self.pushButton_4.setGeometry(QtCore.QRect(580, 260, 93, 28))
        self.pushButton_4.setObjectName("pushButton_4")
        self.label_6 = QtWidgets.QLabel(self.centralwidget)
        self.label_6.setGeometry(QtCore.QRect(620, 230, 121, 16))
        self.label_6.setObjectName("label_6")
        self.label_7 = QtWidgets.QLabel(self.centralwidget)
        self.label_7.setGeometry(QtCore.QRect(620, 110, 141, 101))
        self.label_7.setText("")
        self.label_7.setPixmap(QtGui.QPixmap(":/maylanh/maylanhtat.png"))
        self.label_7.setObjectName("label_7")
        self.label_8 = QtWidgets.QLabel(self.centralwidget)
        self.label_8.setGeometry(QtCore.QRect(70, 310, 51, 41))
        font = QtGui.QFont()
        font.setPointSize(11)
        font.setBold(False)
        font.setWeight(50)
        self.label_8.setFont(font)
        self.label_8.setObjectName("label_8")
        self.label_9 = QtWidgets.QLabel(self.centralwidget)
        self.label_9.setGeometry(QtCore.QRect(40, 470, 121, 16))
        self.label_9.setObjectName("label_9")
        self.pushButton_5 = QtWidgets.QPushButton(self.centralwidget)
        self.pushButton_5.setGeometry(QtCore.QRect(0, 500, 93, 28))
        self.pushButton_5.setObjectName("pushButton_5")
        self.pushButton_6 = QtWidgets.QPushButton(self.centralwidget)
        self.pushButton_6.setGeometry(QtCore.QRect(110, 500, 93, 28))
        self.pushButton_6.setObjectName("pushButton_6")
        self.label_10 = QtWidgets.QLabel(self.centralwidget)
        self.label_10.setGeometry(QtCore.QRect(30, 350, 151, 111))
        self.label_10.setText("")
        self.label_10.setPixmap(QtGui.QPixmap(":/quat/quattat.png"))
        self.label_10.setObjectName("label_10")
        self.label_11 = QtWidgets.QLabel(self.centralwidget)
        self.label_11.setGeometry(QtCore.QRect(650, 310, 51, 41))
        font = QtGui.QFont()
        font.setPointSize(11)
        font.setBold(False)
        font.setWeight(50)
        self.label_11.setFont(font)
        self.label_11.setObjectName("label_11")
        self.pushButton_7 = QtWidgets.QPushButton(self.centralwidget)
        self.pushButton_7.setGeometry(QtCore.QRect(580, 500, 93, 28))
        self.pushButton_7.setObjectName("pushButton_7")
        self.pushButton_8 = QtWidgets.QPushButton(self.centralwidget)
        self.pushButton_8.setGeometry(QtCore.QRect(690, 500, 93, 28))
        self.pushButton_8.setObjectName("pushButton_8")
        self.label_12 = QtWidgets.QLabel(self.centralwidget)
        self.label_12.setGeometry(QtCore.QRect(620, 470, 121, 16))
        self.label_12.setObjectName("label_12")
        self.label_13 = QtWidgets.QLabel(self.centralwidget)
        self.label_13.setGeometry(QtCore.QRect(610, 360, 140, 102))
        self.label_13.setText("")
        self.label_13.setPixmap(QtGui.QPixmap(":/tivi/tivitat.png"))
        self.label_13.setObjectName("label_13")
        self.label_14 = QtWidgets.QLabel(self.centralwidget)
        self.label_14.setGeometry(QtCore.QRect(270, 105, 261, 161))
        self.label_14.setText("")
        self.label_14.setPixmap(QtGui.QPixmap(":/nha/nha.png"))
        self.label_14.setObjectName("label_14")
        self.plot = PlotWidget(self.centralwidget)
        self.plot.setGeometry(QtCore.QRect(215, 280, 355, 260))
        self.plot.setObjectName("plot")
        MainWindow.setCentralWidget(self.centralwidget)
        self.menubar = QtWidgets.QMenuBar(MainWindow)
        self.menubar.setGeometry(QtCore.QRect(0, 0, 800, 26))
        self.menubar.setObjectName("menubar")
        MainWindow.setMenuBar(self.menubar)
        self.statusbar = QtWidgets.QStatusBar(MainWindow)
        self.statusbar.setObjectName("statusbar")
        MainWindow.setStatusBar(self.statusbar)

        self.retranslateUi(MainWindow)
        QtCore.QMetaObject.connectSlotsByName(MainWindow)
        self.init_extra(MainWindow)

    def retranslateUi(self, MainWindow):
        _translate = QtCore.QCoreApplication.translate
        MainWindow.setWindowTitle(_translate("MainWindow", "MainWindow"))
        self.label.setText(_translate("MainWindow", "<html><head/><body><p align=\"center\">BẢNG ĐIỀU KHIỂN</p></body></html>"))
        self.label_2.setText(_translate("MainWindow", "ĐÈN PHÒNG KHÁCH"))
        self.pushButton.setText(_translate("MainWindow", "ON"))
        self.pushButton_2.setText(_translate("MainWindow", "OFF"))
        self.label_3.setText(_translate("MainWindow", "Trạng thái hoạt động "))
        self.label_5.setText(_translate("MainWindow", "MÁY LẠNH"))
        self.pushButton_3.setText(_translate("MainWindow", "OFF"))
        self.pushButton_4.setText(_translate("MainWindow", "ON"))
        self.label_6.setText(_translate("MainWindow", "Trạng thái hoạt động "))
        self.label_8.setText(_translate("MainWindow", "QUẠT"))
        self.label_9.setText(_translate("MainWindow", "Trạng thái hoạt động "))
        self.pushButton_5.setText(_translate("MainWindow", "ON"))
        self.pushButton_6.setText(_translate("MainWindow", "OFF"))
        self.label_11.setText(_translate("MainWindow", "TIVI"))
        self.pushButton_7.setText(_translate("MainWindow", "ON"))
        self.pushButton_8.setText(_translate("MainWindow", "OFF"))
        self.label_12.setText(_translate("MainWindow", "Trạng thái hoạt động "))
    def init_extra(self, MainWindow):
        # tên thiết bị: (hình, trạng thái, nút ON, nút OFF, ảnh bật, ảnh tắt)
        self.devices = {
            "den": (self.label_4, self.label_3, self.pushButton, self.pushButton_2,
                    ":/image/densang.png", ":/image/dentat.png"),
            "maylanh": (self.label_7, self.label_6, self.pushButton_4, self.pushButton_3,
                        ":/maylanh/maylanhbat.png", ":/maylanh/maylanhtat.png"),
            "quat": (self.label_10, self.label_9, self.pushButton_5, self.pushButton_6,
                     ":/quat/quatbat.png", ":/quat/quattat.png"),
            "tivi": (self.label_13, self.label_12, self.pushButton_7, self.pushButton_8,
                     ":/tivi/tivimo.png", ":/tivi/tivitat.png"),
        }
        for name, widgets in self.devices.items():
            self.show_device(name, False)
            widgets[2].clicked.connect(lambda _, n=name: self.toggle_device(n, True))
            widgets[3].clicked.connect(lambda _, n=name: self.toggle_device(n, False))

        self.init_plot()
        self.init_firebase(MainWindow)

    def show_device(self, name, is_on):
        image, status, btn_on, btn_off, on_pix, off_pix = self.devices[name]
        path = on_pix if is_on else off_pix
        pix = QtGui.QPixmap(path)
        if pix.isNull():
            print(f"[WARN] Không nạp được resource: {path}")
        else:
            image.setPixmap(pix.scaled(image.size(), QtCore.Qt.KeepAspectRatio,
                                       QtCore.Qt.SmoothTransformation))
        status.setText("Trạng thái: ON" if is_on else "Trạng thái: OFF")
        status.setStyleSheet("color: #16a34a; font-weight: bold;" if is_on else "color: #64748b;")
        btn_on.setStyleSheet(STYLE_BTN_ON if is_on else STYLE_BTN_IDLE)
        btn_off.setStyleSheet(STYLE_BTN_IDLE if is_on else STYLE_BTN_OFF)

    def init_plot(self):
        import random
        from collections import deque

        self.plot.setBackground("w")
        self.plot.addLegend(offset=(40, 2), colCount=2)
        self.plot.showGrid(y=True, alpha=0.2)
        self.plot.setYRange(0, 110)
        self.plot.setXRange(-30, 0)
        self.plot.setMouseEnabled(x=False, y=False)
        self.line_t = self.plot.plot(pen=pg.mkPen("#e8590c", width=2),
                                     name="Nhiệt độ (°C)", antialias=True)
        self.line_h = self.plot.plot(pen=pg.mkPen("#1c7ed6", width=2),
                                     name="Độ ẩm (%)", antialias=True)

        times = [i / 10 - 30 for i in range(301)]
        temps = deque([30.0] * 301, maxlen=301)
        hums = deque([68.0] * 301, maxlen=301)

        def fake_data():
            temps.append(min(33, max(27, temps[-1] + random.uniform(-0.15, 0.15))))
            hums.append(min(80, max(55, hums[-1] + random.uniform(-0.4, 0.4))))
            self.line_t.setData(times, list(temps))
            self.line_h.setData(times, list(hums))
            self.plot.setTitle(f"{temps[-1]:.1f} °C  |  {hums[-1]:.0f} %", color="#222")

        self.timer = QtCore.QTimer(self.plot)
        self.timer.timeout.connect(fake_data)
        self.timer.start(100)
        cw = self.plot.parentWidget()
        cw.setStyleSheet("#centralwidget { background: white; }")

        # đường kẻ chia 3 cột và chia hàng thiết bị
        for x, y, w, h in [(211, 75, 1, 465), (576, 75, 1, 465),
                           (12, 298, 188, 1), (590, 298, 188, 1)]:
            line = QtWidgets.QFrame(cw)
            line.setGeometry(x, y, w, h)
            line.setStyleSheet("background: #d0d0d0;")
            line.show()

        # canh nút cách đều mép cửa sổ
        for btn, x in [(self.pushButton, 8), (self.pushButton_2, 108),
                       (self.pushButton_5, 8), (self.pushButton_6, 108),
                       (self.pushButton_4, 589), (self.pushButton_3, 689),
                       (self.pushButton_7, 589), (self.pushButton_8, 689)]:
            btn.move(x, btn.y())

        self.plot.hideButtons()

    def init_firebase(self, MainWindow):
        self.fb = FirebaseDeviceClient(FIREBASE_URL)
        self.last_state = {}
        self.pending = {}
        self.poll_thread = FirebasePollThread(self.fb, interval_ms=300, parent=MainWindow)
        self.poll_thread.data_received.connect(self.on_remote_data)
        self.poll_thread.error_occurred.connect(lambda msg: print(f"[Firebase Poll lỗi]: {msg}"))
        self.poll_thread.start()
        QtWidgets.QApplication.instance().aboutToQuit.connect(self.poll_thread.stop)

    def toggle_device(self, name, is_on):
        self.show_device(name, is_on)
        self.pending[name] = QtCore.QElapsedTimer()
        self.pending[name].start()

        def worker():
            if self.fb.set_device(name, is_on):
                self.last_state[name] = is_on

        threading.Thread(target=worker, daemon=True).start()

    def on_remote_data(self, data):
        for name, value in data.items():
            if name not in self.devices:
                continue
            timer = self.pending.get(name)
            if timer is not None and timer.elapsed() < 2500:
                continue
            state = bool(value)
            if self.last_state.get(name) != state:
                self.last_state[name] = state
                self.show_device(name, state)


from pyqtgraph import PlotWidget
if __name__ == "__main__":
    app = QtWidgets.QApplication(sys.argv)
    MainWindow = QtWidgets.QMainWindow()
    ui = Ui_MainWindow()
    ui.setupUi(MainWindow)
    MainWindow.show()
    sys.exit(app.exec_())