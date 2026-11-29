from PySide6.QtCore import QThread, Signal

from hackersghost_ai.core.update_service import UpdateError


class UpdateWorker(QThread):
    succeeded = Signal(object)
    failed = Signal(str)

    def __init__(self, service, parent=None, *, release=None, destination=None, install=False, desktop_dir=None, archive_path=None):
        super().__init__(parent)
        self.service = service
        self.release = release
        self.destination = destination
        self.install = install
        self.desktop_dir = desktop_dir
        self.archive_path = archive_path

    def run(self):
        try:
            if self.release is None:
                result = self.service.check()
            elif self.install:
                kwargs = {"desktop_dir": self.desktop_dir}
                if self.archive_path is not None:
                    kwargs["archive_path"] = self.archive_path
                result = self.service.install_release(self.release, **kwargs)
            else:
                result = self.service.download_release(self.release, self.destination)
            self.succeeded.emit(result)
        except UpdateError as error:
            self.failed.emit(str(error))
        except Exception:
            self.failed.emit("The update operation failed. The installed application was not changed.")
