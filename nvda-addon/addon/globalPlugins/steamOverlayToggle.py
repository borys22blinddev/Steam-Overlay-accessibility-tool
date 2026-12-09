import os
import subprocess
import threading
import globalPluginHandler
import ui
import wx
from scriptHandler import script

EXE_NAME = "steam-overlay-access.exe"
EXE = os.path.join(os.environ["LOCALAPPDATA"], "steam-overlay-access", EXE_NAME)
NO_WINDOW = 0x08000000


def _running():
	out = subprocess.run(["tasklist", "/FI", "IMAGENAME eq " + EXE_NAME, "/NH"],
		capture_output=True, text=True, creationflags=NO_WINDOW).stdout
	return EXE_NAME.lower() in out.lower()


def _toggle():
	if _running():
		subprocess.run(["taskkill", "/F", "/T", "/IM", EXE_NAME], capture_output=True, creationflags=NO_WINDOW)
		msg = "Steam Overlay Access wyłączony"
	elif os.path.isfile(EXE):
		subprocess.Popen([EXE, "--daemon"], cwd=os.path.dirname(EXE), close_fds=True,
			creationflags=NO_WINDOW | subprocess.DETACHED_PROCESS)
		msg = "Steam Overlay Access włączony"
	else:
		msg = "Nie znaleziono programu Steam Overlay Access"
	wx.CallAfter(ui.message, msg)


class GlobalPlugin(globalPluginHandler.GlobalPlugin):
	scriptCategory = "Steam Overlay Access"

	@script(description="Włącza lub wyłącza Steam Overlay Access", gesture="kb:NVDA+shift+o")
	def script_toggle(self, gesture):
		threading.Thread(target=_toggle, daemon=True).start()
