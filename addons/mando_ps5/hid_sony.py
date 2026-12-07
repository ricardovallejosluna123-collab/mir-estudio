# -*- coding: utf-8 -*-
"""Lectura directa (HID) del mando de PlayStation en Windows, sin programas extra.

Funciona aunque Windows no lo muestre como "joystick" clásico. Un hilo en segundo plano
lee los informes del mando y deja el estado de los botones en ESTADO["bits"] con el
mismo orden que usa el complemento: 0 cuadrado, 1 X, 2 círculo, 3 triángulo,
4 L1, 5 R1, 6 L2, 7 R2, 8 Create/Share, 9 Options, 10 L3, 11 R3.
"""
import sys, time, threading, ctypes
from ctypes import wintypes

SONY = 0x054C
MANDOS = {0x0CE6: "DualSense (PS5)", 0x0DF2: "DualSense Edge", 0x05C4: "DualShock 4", 0x09CC: "DualShock 4 v2", 0x0BA0: "Adaptador DS4"}

ESTADO = {"bits": None, "nombre": None, "ruta": None, "bt": None, "error": "", "sony_vistos": 0, "informes": 0, "ultimo_id": None}

if sys.platform.startswith("win"):
    _hid = ctypes.WinDLL("hid")
    _setup = ctypes.WinDLL("setupapi")
    _k32 = ctypes.WinDLL("kernel32", use_last_error=True)

    class GUID(ctypes.Structure):
        _fields_ = [("Data1", ctypes.c_uint32), ("Data2", ctypes.c_uint16), ("Data3", ctypes.c_uint16), ("Data4", ctypes.c_ubyte * 8)]

    class SP_DEVICE_INTERFACE_DATA(ctypes.Structure):
        _fields_ = [("cbSize", wintypes.DWORD), ("InterfaceClassGuid", GUID), ("Flags", wintypes.DWORD), ("Reserved", ctypes.c_void_p)]

    class HIDD_ATTRIBUTES(ctypes.Structure):
        _fields_ = [("Size", wintypes.ULONG), ("VendorID", ctypes.c_ushort), ("ProductID", ctypes.c_ushort), ("VersionNumber", ctypes.c_ushort)]

    _hid.HidD_GetHidGuid.argtypes = [ctypes.POINTER(GUID)]
    _hid.HidD_GetAttributes.argtypes = [wintypes.HANDLE, ctypes.POINTER(HIDD_ATTRIBUTES)]
    _hid.HidD_GetAttributes.restype = wintypes.BOOLEAN
    _hid.HidD_GetFeature.argtypes = [wintypes.HANDLE, ctypes.c_void_p, wintypes.ULONG]
    _hid.HidD_GetFeature.restype = wintypes.BOOLEAN
    _setup.SetupDiGetClassDevsW.argtypes = [ctypes.POINTER(GUID), wintypes.LPCWSTR, wintypes.HWND, wintypes.DWORD]
    _setup.SetupDiGetClassDevsW.restype = ctypes.c_void_p
    _setup.SetupDiEnumDeviceInterfaces.argtypes = [ctypes.c_void_p, ctypes.c_void_p, ctypes.POINTER(GUID), wintypes.DWORD, ctypes.POINTER(SP_DEVICE_INTERFACE_DATA)]
    _setup.SetupDiEnumDeviceInterfaces.restype = wintypes.BOOL
    _setup.SetupDiGetDeviceInterfaceDetailW.argtypes = [ctypes.c_void_p, ctypes.POINTER(SP_DEVICE_INTERFACE_DATA), ctypes.c_void_p, wintypes.DWORD, ctypes.POINTER(wintypes.DWORD), ctypes.c_void_p]
    _setup.SetupDiGetDeviceInterfaceDetailW.restype = wintypes.BOOL
    _setup.SetupDiDestroyDeviceInfoList.argtypes = [ctypes.c_void_p]
    _k32.CreateFileW.argtypes = [wintypes.LPCWSTR, wintypes.DWORD, wintypes.DWORD, ctypes.c_void_p, wintypes.DWORD, wintypes.DWORD, wintypes.HANDLE]
    _k32.CreateFileW.restype = wintypes.HANDLE
    _k32.ReadFile.argtypes = [wintypes.HANDLE, ctypes.c_void_p, wintypes.DWORD, ctypes.POINTER(wintypes.DWORD), ctypes.c_void_p]
    _k32.ReadFile.restype = wintypes.BOOL
    _k32.CloseHandle.argtypes = [wintypes.HANDLE]

INVALID = ctypes.c_void_p(-1).value
GENERIC_READ, GENERIC_WRITE = 0x80000000, 0x40000000
SHARE_RW = 0x1 | 0x2
OPEN_EXISTING = 3


def _rutas_hid():
    g = GUID()
    _hid.HidD_GetHidGuid(ctypes.byref(g))
    h = _setup.SetupDiGetClassDevsW(ctypes.byref(g), None, None, 0x2 | 0x10)
    rutas = []
    if not h or h == INVALID:
        return rutas
    try:
        i = 0
        while True:
            d = SP_DEVICE_INTERFACE_DATA()
            d.cbSize = ctypes.sizeof(SP_DEVICE_INTERFACE_DATA)
            if not _setup.SetupDiEnumDeviceInterfaces(h, None, ctypes.byref(g), i, ctypes.byref(d)):
                break
            i += 1
            req = wintypes.DWORD(0)
            _setup.SetupDiGetDeviceInterfaceDetailW(h, ctypes.byref(d), None, 0, ctypes.byref(req), None)
            if not req.value:
                continue
            buf = ctypes.create_string_buffer(req.value + 8)
            ctypes.c_uint32.from_buffer(buf).value = 8 if ctypes.sizeof(ctypes.c_void_p) == 8 else 6
            if _setup.SetupDiGetDeviceInterfaceDetailW(h, ctypes.byref(d), buf, req.value, None, None):
                rutas.append(ctypes.wstring_at(ctypes.addressof(buf) + 4))
    finally:
        _setup.SetupDiDestroyDeviceInfoList(h)
    return rutas


def _buscar():
    vistos = 0
    for ruta in _rutas_hid():
        bajo = ruta.lower()
        if "054c" not in bajo:
            continue
        h = _k32.CreateFileW(ruta, 0, SHARE_RW, None, OPEN_EXISTING, 0, None)
        if h == INVALID or not h:
            continue
        a = HIDD_ATTRIBUTES()
        a.Size = ctypes.sizeof(HIDD_ATTRIBUTES)
        ok = _hid.HidD_GetAttributes(h, ctypes.byref(a))
        _k32.CloseHandle(h)
        if ok and a.VendorID == SONY:
            vistos += 1
            if a.ProductID in MANDOS:
                ESTADO["sony_vistos"] = vistos
                return ruta, a.ProductID
    ESTADO["sony_vistos"] = vistos
    return None, None


def _bits(b1, b2):
    return ((b1 >> 4) & 0x0F) | (b2 << 4)


def _decodificar(r, n, bt, ps5):
    rid = r[0]
    ESTADO["ultimo_id"] = rid
    try:
        if ps5:
            if rid == 0x31 and n >= 12:          # Bluetooth, informe completo
                return _bits(r[9], r[10])
            if rid == 0x01:
                if bt:                           # Bluetooth, informe simple
                    return _bits(r[5], r[6])
                return _bits(r[8], r[9])         # cable USB
        else:                                    # DualShock 4
            if rid == 0x11 and n >= 9:
                return _bits(r[7], r[8])
            if rid == 0x01:
                return _bits(r[5], r[6])
    except IndexError:
        pass
    return None


def _bucle():
    while True:
        try:
            ruta, pid = _buscar()
        except Exception as e:
            ESTADO["error"] = "búsqueda: %r" % (e,)
            ruta = None
        if not ruta:
            ESTADO.update(bits=None, nombre=None, ruta=None)
            time.sleep(2)
            continue
        h = _k32.CreateFileW(ruta, GENERIC_READ | GENERIC_WRITE, SHARE_RW, None, OPEN_EXISTING, 0, None)
        if h == INVALID or not h:
            h = _k32.CreateFileW(ruta, GENERIC_READ, SHARE_RW, None, OPEN_EXISTING, 0, None)
        if h == INVALID or not h:
            ESTADO["error"] = "No se pudo abrir el mando (error %d). ¿Lo tiene acaparado otro programa (DS4Windows, DSX, HidHide)?" % ctypes.get_last_error()
            time.sleep(3)
            continue
        bajo = ruta.lower()
        bt = "00001124" in bajo or "_vid&0002" in bajo or "bthenum" in bajo
        ps5 = pid in (0x0CE6, 0x0DF2)
        ESTADO.update(nombre=MANDOS.get(pid), ruta=ruta, bt=bt, error="")
        if ps5 and bt:
            # pedir el informe de calibración hace que el mando pase al informe completo (0x31)
            try:
                f = (ctypes.c_ubyte * 41)()
                f[0] = 0x05
                _hid.HidD_GetFeature(h, f, 41)
            except Exception:
                pass
        buf = (ctypes.c_ubyte * 1024)()
        leidos = wintypes.DWORD(0)
        while True:
            if not _k32.ReadFile(h, buf, 1024, ctypes.byref(leidos), None):
                ESTADO["error"] = "Se cortó la lectura (error %d)" % ctypes.get_last_error()
                break
            ESTADO["informes"] += 1
            b = _decodificar(buf, leidos.value, bt, ps5)
            if b is not None:
                ESTADO["bits"] = b
        _k32.CloseHandle(h)
        ESTADO.update(bits=None, nombre=None)
        time.sleep(1)


_hilo = None


def iniciar():
    global _hilo
    if _hilo is None and sys.platform.startswith("win"):
        _hilo = threading.Thread(target=_bucle, name="mando_ps5_hid", daemon=True)
        _hilo.start()
