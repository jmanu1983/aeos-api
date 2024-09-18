from PyInstaller.utils.hooks import copy_metadata, collect_submodules, collect_data_files

datas = copy_metadata('pywin32')
hiddenimports = collect_submodules('win32com')
datas += collect_data_files('win32com')
