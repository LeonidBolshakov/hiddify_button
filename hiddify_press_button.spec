a = Analysis(
    ['src/hiddify/hiddify_press_button.py'],
    pathex=['src'],
    binaries=[
    (
        r'.venv\Lib\site-packages\pywin32_system32\pywintypes314.dll',
        '.'
    ),
    (
        r'.venv\Lib\site-packages\pywin32_system32\pythoncom314.dll',
        '.'
    ),
],
    datas=[],
    hiddenimports=[
        'win32ui',
        'win32gui',
        'win32con',
        'pywintypes',
        'pythoncom',
    ],    hookspath=[],
    hooksconfig={},
    runtime_hooks=[],
    excludes=[],
    noarchive=False,
    optimize=0,
)
pyz = PYZ(a.pure)

exe = EXE(
    pyz,
    a.scripts,
    a.binaries,
    a.datas,
    [],
    name='hiddify_press_button',
    debug=False,
    bootloader_ignore_signals=False,
    strip=False,
    upx=True,
    upx_exclude=[],
    runtime_tmpdir=None,
    console=False,
    disable_windowed_traceback=False,
    argv_emulation=False,
    target_arch=None,
    codesign_identity=None,
    entitlements_file=None,
    uac_admin=True,
)
