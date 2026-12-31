import ctypes as c, os, sys
os.environ["SteamAppId"] = "236850"
S = c.CDLL(os.path.expanduser("~/.local/share/Steam/steamapps/common/Europa Universalis IV/libsteam_api.so")); S.SteamAPI_Init.restype = c.c_bool
if not S.SteamAPI_Init(): sys.exit("no answer")
print("steam answers"); S.SteamAPI_Shutdown()
