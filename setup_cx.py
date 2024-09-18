import cx_Freeze
import sys
import os

# Include any necessary DLLs
os.environ['TCL_LIBRARY'] = r'C:\path\to\tcl\tcl8.6'
os.environ['TK_LIBRARY'] = r'C:\path\to\tk\tk8.6'

base = None

if sys.platform == 'win32':
    base = 'Win32Service'

executables = [cx_Freeze.Executable(
    "service.py", base=base, targetName="service.exe")]

cx_Freeze.setup(
    name="AEOS Web Service",
    options={
        "build_exe": {
            "packages": ["os", "win32serviceutil", "win32service", "win32event", "servicemanager", "win32timezone"],
            "includes": ["win32timezone"],
            "include_files": ["app.py"]
        }
    },
    version="0.1",
    description="AEOS Web Service as a Windows Service",
    executables=executables
)
