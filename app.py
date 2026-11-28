import os
import gi
gi.require_version('Gtk', '3.0')
gi.require_version('WebKit2', '4.1')
from gi.repository import Gtk, WebKit2

win = Gtk.Window(title="Win10 OS")
win.set_default_size(1280, 800)
win.connect("destroy", Gtk.main_quit)

webview = WebKit2.WebView()
webview.load_uri("file:///app/share/htmlapp/win10_os_v4.html")

win.add(webview)
win.show_all()
Gtk.main()
