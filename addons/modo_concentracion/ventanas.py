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
    k.OpenProcess.argtypes = [w.DWORD, w.BOOL, w.DWORD]
    k.OpenProcess.restype = w.HANDLE
    k.CloseHandle.argtypes = [w.HANDLE]
    k.QueryFullProcessImageNameW.argtypes = [w.HANDLE, w.DWORD, w.LPWSTR, ctypes.POINTER(w.DWORD)]


def delante():
    """(hwnd, exe, titulo, es_anki)"""
    if not ES_WINDOWS:
        return None, "", "", True
    h = u.GetForegroundWindow()
    if not h:
        return None, "", "", False
    t = ctypes.create_unicode_buffer(512)
    u.GetWindowTextW(h, t, 512)
    pid = w.DWORD()
    u.GetWindowThreadProcessId(h, ctypes.byref(pid))
    if pid.value == os.getpid():
        return h, "anki", t.value, True
    exe, p = "", k.OpenProcess(0x1000, False, pid.value)
    if p:
        b, n = ctypes.create_unicode_buffer(1024), w.DWORD(1024)
        if k.QueryFullProcessImageNameW(p, 0, b, ctypes.byref(n)):
            exe = os.path.basename(b.value)
        k.CloseHandle(p)
    return h, exe, t.value, False


def minimizar(h):
    if ES_WINDOWS and h:
        u.ShowWindow(h, 6)


def traer(h):
    if ES_WINDOWS and h and u.IsWindow(h):
        if u.IsIconic(h):
            u.ShowWindow(h, 9)
        u.SetForegroundWindow(h)
        return True
    return False
