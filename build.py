import os
import subprocess


def run_setup():
    print("Running setup...")
    subprocess.run(["python", "setup_gui.py"])


def build_executable():
    print("Building executables...")
    result = subprocess.run(["pyinstaller", "--onefile", "app.py"])
    if result.returncode != 0:
        print("Failed to build app.py executable.")
    result = subprocess.run(["pyinstaller", "--onefile", "service.py"])
    if result.returncode != 0:
        print("Failed to build service.py executable.")
    result = subprocess.run(["pyinstaller", "--onefile", "setup_gui.py"])
    if result.returncode != 0:
        print("Failed to build setup_gui.py executable.")


def install_service():
    print("Installing service...")
    result = subprocess.run(["dist\\service.exe", "install"])
    if result.returncode != 0:
        print("Failed to install service.")
        return False
    result = subprocess.run(["dist\\service.exe", "start"])
    if result.returncode != 0:
        print("Failed to start service.")
        return False
    print("Service installed and started successfully.")
    return True


if __name__ == "__main__":
    run_setup()
    build_executable()
    if not install_service():
        print("There was an error installing or starting the service.")
    else:
        print("Setup completed successfully.")
