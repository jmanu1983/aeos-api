"""
Windows Service wrapper for the AEOS API Gateway.

Install:   python service.py install
Start:     python service.py start
Stop:      python service.py stop
Remove:    python service.py remove
"""

import os
import subprocess

import servicemanager
import win32event
import win32service
import win32serviceutil


class AeosApiService(win32serviceutil.ServiceFramework):
    """Run the AEOS Flask API as a Windows service."""

    _svc_name_ = "AEOS_API"
    _svc_display_name_ = "AEOS API Gateway"
    _svc_description_ = "REST API gateway for the Nedap AEOS access control system"

    def __init__(self, args):
        super().__init__(args)
        self.hWaitStop = win32event.CreateEvent(None, 0, 0, None)
        self.process = None

    def SvcStop(self):
        """Handle service stop request."""
        self.ReportServiceStatus(win32service.SERVICE_STOP_PENDING)
        if self.process:
            self.process.terminate()
        win32event.SetEvent(self.hWaitStop)

    def SvcDoRun(self):
        """Start the Flask application as a subprocess."""
        servicemanager.LogMsg(
            servicemanager.EVENTLOG_INFORMATION_TYPE,
            servicemanager.PYS_SERVICE_STARTED,
            (self._svc_name_, ""),
        )
        app_dir = os.path.dirname(os.path.abspath(__file__))
        self.process = subprocess.Popen(
            ["python", os.path.join(app_dir, "app.py")],
            cwd=app_dir,
        )
        win32event.WaitForSingleObject(self.hWaitStop, win32event.INFINITE)


if __name__ == "__main__":
    win32serviceutil.HandleCommandLine(AeosApiService)
