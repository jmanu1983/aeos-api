from PyInstaller.utils.hooks import collect_submodules, copy_metadata

hiddenimports = collect_submodules('win32com')
datas = copy_metadata('pywin32')
