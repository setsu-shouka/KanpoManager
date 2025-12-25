import sys

from cx_Freeze import setup, Executable


# Dependencies are automatically detected, but it might need
# fine tuning.
buildOptions = dict(
    packages=[], excludes=[],
    include_files=['Resource', 'clinic.sqlite', 'gd_bundle-g2-g1.crt'],
    includes=['queue', 'idna.idnadata']
)

name = 'Clinic_Meds'
base = None

if sys.platform == 'win32':
    name = name + '.exe'
    base = "Win32GUI"

executables = [
    Executable('clinic_main.py', base=base, targetName=name)
]

setup(name=name,
      version='1.0',
      description='Program for Clinic Herbs and Meds Management',
      options=dict(build_exe=buildOptions),
      executables=executables)
