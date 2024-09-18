import tkinter
import os

tcl_path = os.path.join(os.path.dirname(tkinter.__file__), 'tcl', 'tcl8.6')
tk_path = os.path.join(os.path.dirname(tkinter.__file__), 'tcl', 'tk8.6')

print(f"TCL path: {tcl_path}")
print(f"TK path: {tk_path}")
