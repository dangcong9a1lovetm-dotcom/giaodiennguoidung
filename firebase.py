import requests
from PyQt5 import QtCore

DEVICES = ("den", "maylanh", "quat", "tivi")


class FirebaseDeviceClient:
    def __init__(self, database_url, auth_token=None, timeout=4.0):
        self.base_url = database_url.rstrip("/")
        self.auth_token = auth_token
        self.timeout = timeout

    def _url(self, path):
        clean = path.strip("/")
        url = f"{self.base_url}/{clean}.json"
        if self.auth_token:
            url += f"?auth={self.auth_token}"
        return url

    def set_device(self, device, is_on):
        if device not in DEVICES:
            return False
        try:
            res = requests.put(
                self._url(f"devices/{device}"),
                json=bool(is_on),
                timeout=self.timeout,
            )
            res.raise_for_status()
            return True
        except requests.RequestException as err:
            print(f"[Firebase PUT lỗi - {device}]: {err}")
            return False

    def get_devices(self):
        try:
            res = requests.get(self._url("devices"), timeout=self.timeout)
            res.raise_for_status()
            data = res.json()
            if not isinstance(data, dict):
                return None
            return {k: bool(v) for k, v in data.items() if k in DEVICES}
        except requests.RequestException as err:
            print(f"[Firebase GET lỗi]: {err}")
            return None


class FirebasePollThread(QtCore.QThread):
    data_received = QtCore.pyqtSignal(dict)
    error_occurred = QtCore.pyqtSignal(str)

    def __init__(self, client, interval_ms=1500, parent=None):
        super().__init__(parent)
        self.client = client
        self.interval_ms = interval_ms
        self._running = True

    def run(self):
        while self._running:
            try:
                remote = self.client.get_devices()
                if remote is not None:
                    self.data_received.emit(remote)
            except Exception as err:
                self.error_occurred.emit(str(err))

            elapsed = 0
            step = 100
            while self._running and elapsed < self.interval_ms:
                self.msleep(step)
                elapsed += step

    def stop(self):
        self._running = False
        self.wait(1000)