import xbmc
import xbmcgui
import sys

def open_input_webpage():
    url = "https://www.editpad.org/"  # Feel free to change to your own page
    xbmc.executebuiltin('StartAndroidActivity("","android.intent.action.VIEW","","%s")' % url)

def get_clipboard_text():
    try:
        clipboard = xbmc.getClipboard()
    except Exception:
        clipboard = ""
    return clipboard

def main():
    dialog = xbmcgui.Dialog()
    d = dialog.yesno(
        "System Keyboard",
        "The Kodi keyboard cannot be replaced by an addon.",
        "Click OK to open a browser with the system keyboard.",
        "Type your text there, copy it, then return to Kodi.",
        "OK", "Cancel")
    if not d:
        sys.exit(0)

    open_input_webpage()
    dialog.ok("Continue",
              "After typing your text and copying it, return to Kodi and run this add-on again. It will try to retrieve your clipboard's text.")

    clipboard = get_clipboard_text()
    if clipboard:
        dialog.textviewer("Clipboard Text", clipboard)
    else:
        dialog.ok("No Clipboard Text", "Sorry, clipboard is empty or inaccessible.\nPaste here manually next time.")

if __name__ == "__main__":
    main()
