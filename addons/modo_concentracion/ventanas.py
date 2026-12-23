# -*- coding: utf-8 -*-
"""Qué ventana está delante y cómo volver a la de estudio (solo Windows). Nunca cierra nada: solo minimiza."""
import os, sys
ES_WINDOWS = sys.platform == "win32"
if ES_WINDOWS:
    import ctypes
    from ctypes import wintypes as w
    u = ctypes.WinDLL("user32", use_last_error=True)
    k = ctypes.WinDLL("kernel32", use_last_error=True)
    u.GetForegroundWindow.restype = w.HWND
    u.GetForegroundWindow.argtypes = []
    u.GetWindowTextW.argtypes = [w.HWND, w.LPWSTR, ctypes.c_int]
    u.GetWindowThreadProcessId.argtypes = [w.HWND, ctypes.POINTER(w.DWORD)]
    u.GetWindowThreadProcessId.restype = w.DWORD
    u.ShowWindow.argtypes = [w.HWND, ctypes.c_int]
    u.IsWindow.argtypes = [w.HWND]
    u.IsIconic.argtypes = [w.HWND]
    u.SetForegroundWindow.argtypes = [w.HWND]
    u.SetWindowPos.argtypes = [w.HWND, w.HWND, ctypes.c_int, ctypes.c_int, ctypes.c_int, ctypes.c_int, w.UINT]
    u.GetWindowRect.argtypes = [w.HWND, ctypes.POINTER(w.RECT)]
    u.IsWindowVisible.argtypes = [w.HWND]
    u.MonitorFromWindow.argtypes = [w.HWND, w.DWORD]
    u.MonitorFromWindow.restype = w.HANDLE
    u.keybd_event.argtypes = [w.BYTE, w.BYTE, w.DWORD, ctypes.c_size_t]

    class _MI(ctypes.Structure):
        _fields_ = [("cbSize", w.DWORD), ("rcMonitor", w.RECT), ("rcWork", w.RECT), ("dwFlags", w.DWORD)]
    u.GetMonitorInfoW.argtypes = [w.HANDLE, ctypes.POINTER(_MI)]
    _ENUM = ctypes.WINFUNCTYPE(w.BOOL, w.HWND, w.LPARAM)
    u.EnumWindows.argtypes = [_ENUM, w.LPARAM]
    k.OpenProcess.argtypes = [w.DWORD, w.BOOL, w.DWORD]
    k.OpenProcess.restype = w.HANDLE
    k.CloseHandle.argtypes = [w.HANDLE]
    k.QueryFullProcessImageNameW.argtypes = [w.HANDLE, w.DWORD, w.LPWSTR, ctypes.POINTER(w.DWORD)]


def _datos(h):
    """(exe, titulo, es_anki) de una ventana"""
    t = ctypes.create_unicode_buffer(512)
    u.GetWindowTextW(h, t, 512)
    pid = w.DWORD()
    u.GetWindowThreadProcessId(h, ctypes.byref(pid))
    if pid.value == os.getpid():
        return "anki", t.value, True
    exe, p = "", k.OpenProcess(0x1000, False, pid.value)
    if p:
        b, n = ctypes.create_unicode_buffer(1024), w.DWORD(1024)
        if k.QueryFullProcessImageNameW(p, 0, b, ctypes.byref(n)):
            exe = os.path.basename(b.value)
        k.CloseHandle(p)
    return exe, t.value, False


def delante():
    """(hwnd, exe, titulo, es_anki)"""
    if not ES_WINDOWS:
        return None, "", "", True
    h = u.GetForegroundWindow()
    if not h:
        return None, "", "", False
    return (h,) + _datos(h)


def buscar_whatsapp():
    """Ventana de la aplicación de WhatsApp (no la del navegador), o None"""
    if not ES_WINDOWS:
        return None
    r = []

    def f(h, _):
        if u.IsWindowVisible(h):
            exe, t, mia = _datos(h)
            exe = exe.lower()
            if t and not mia and ("whatsapp" in exe or (exe == "applicationframehost.exe" and "whatsapp" in t.lower())):
                r.append(h)
        return True
    u.EnumWindows(_ENUM(f), 0)
    return r[0] if r else None


def hay_whatsapp():
    """¿Está instalada la aplicación? (el enlace whatsapp: está registrado en Windows)"""
    if not ES_WINDOWS:
        return False
    import winreg
    for raiz, ruta in ((winreg.HKEY_CLASSES_ROOT, "whatsapp"), (winreg.HKEY_CURRENT_USER, r"Software\Classes\whatsapp")):
        try:
            winreg.CloseKey(winreg.OpenKey(raiz, ruta))
            return True
        except OSError:
            pass
    return False


def abrir_whatsapp():
    os.startfile("whatsapp:")


def ventanita(h, h_anki, ancho, alto, hueco):
    """Pone la ventana pequeña abajo a la derecha, por encima de las demás"""
    if not (ES_WINDOWS and h and u.IsWindow(h)):
        return
    mi = _MI()
    mi.cbSize = ctypes.sizeof(_MI)
    u.GetMonitorInfoW(u.MonitorFromWindow(h_anki, 2), ctypes.byref(mi))
    a = mi.rcWork
    u.ShowWindow(h, 9)
    u.SetWindowPos(h, w.HWND(-1), a.right - ancho, a.top, ancho, alto, 0x40)
    r = w.RECT()          # WhatsApp puede imponer un tamaño mínimo: se coloca con el que haya quedado
    u.GetWindowRect(h, ctypes.byref(r))
    u.SetWindowPos(h, w.HWND(-1), a.right - (r.right - r.left), max(a.top, a.bottom - (r.bottom - r.top) - hueco), 0, 0, 0x41)
    traer(h)


def soltar(h):
    """Deja la ventana como una normal y la minimiza"""
    if ES_WINDOWS and h and u.IsWindow(h):
        u.SetWindowPos(h, w.HWND(-2), 0, 0, 0, 0, 0x13)
        u.ShowWindow(h, 6)


def minimizar(h):
    if ES_WINDOWS and h:
        u.ShowWindow(h, 6)


def traer(h):
    """La pone delante. Devuelve True si de verdad ha quedado delante."""
    if not (ES_WINDOWS and h and u.IsWindow(h)):
        return False
    if u.IsIconic(h):
        u.ShowWindow(h, 9)
    u.SetForegroundWindow(h)
    if u.GetForegroundWindow() != h:      # Windows a veces no deja cambiar de ventana: con Alt sí
        u.keybd_event(0x12, 0, 0, 0)
        u.keybd_event(0x12, 0, 2, 0)
        u.SetForegroundWindow(h)
    if u.GetForegroundWindow() != h:      # último recurso: ponerla por encima de todas un instante
        u.SetWindowPos(h, w.HWND(-1), 0, 0, 0, 0, 0x43)
        u.SetWindowPos(h, w.HWND(-2), 0, 0, 0, 0, 0x43)
        u.SetForegroundWindow(h)
    return u.GetForegroundWindow() == h


def existe(h):
    return bool(ES_WINDOWS and h and u.IsWindow(h))


def buscar_claude():
    """Ventana de Claude: primero la aplicación (la más grande); si no, un navegador con Claude delante"""
    if not ES_WINDOWS:
        return None
    app, nav = [], []

    def f(h, _):
        if u.IsWindowVisible(h):
            exe, t, mia = _datos(h)
            if t and not mia:
                r = w.RECT()
                u.GetWindowRect(h, ctypes.byref(r))
                x = (u.IsIconic(h) and 1 << 30 or (r.right - r.left) * (r.bottom - r.top), h)
                if exe.lower() == "claude.exe":
                    app.append(x)
                elif exe.lower() in ("chrome.exe", "msedge.exe", "firefox.exe", "brave.exe", "opera.exe", "vivaldi.exe") and "claude" in t.lower() and "youtube" not in t.lower():
                    nav.append(x)
        return True
    u.EnumWindows(_ENUM(f), 0)
    return max(app or nav)[1] if app or nav else None


def abrir_claude():
    """La aplicación si está instalada (enlace claude:). False si no lo está."""
    import winreg
    for raiz, ruta in ((winreg.HKEY_CLASSES_ROOT, "claude"), (winreg.HKEY_CURRENT_USER, r"Software\Classes\claude")):
        try:
            winreg.CloseKey(winreg.OpenKey(raiz, ruta))
            os.startfile("claude://")
            return True
        except OSError:
            pass
    return False


def maximizar(h):
    """Pantalla grande. Si ya la ocupa entera (también con F11), no la toca."""
    if not (ES_WINDOWS and h and u.IsWindow(h)):
        return
    mi, r = _MI(), w.RECT()
    mi.cbSize = ctypes.sizeof(_MI)
    u.GetMonitorInfoW(u.MonitorFromWindow(h, 2), ctypes.byref(mi))
    u.GetWindowRect(h, ctypes.byref(r))
    a = mi.rcWork
    if not (r.left <= a.left and r.top <= a.top and r.right >= a.right and r.bottom >= a.bottom):
        u.ShowWindow(h, 3)
