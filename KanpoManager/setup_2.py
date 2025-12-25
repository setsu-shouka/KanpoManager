# coding: utf-8
from cx_Freeze import setup, Executable
import os
import sys

name = 'Clinic_Meds'
base = None

options = {
    "build_exe": {
        'include_files': ['Resource', 'clinic.sqlite'],
        'includes': ['queue', 'idna.idnadata']
    },
}
PYTHON_INSTALL_DIR = os.path.dirname(os.path.dirname(os.__file__))
if sys.platform == "win32":
    options["build_exe"]['include_files'] = [
        os.path.join(PYTHON_INSTALL_DIR, 'DLLs', 'libcrypto-1_1-x64.dll'),
        os.path.join(PYTHON_INSTALL_DIR, 'DLLs', 'libssl-1_1-x64.dll'),
     ]
    name = name + '.exe'
    base = "Win32GUI"

executables = [
    Executable('clinic_main.py', base=base, targetName=name)
]

setup(
    name=name,
    version='1.0',
    description='Program for Clinic Herbs and Meds Management',
    options=options,
    executables=executables
)
