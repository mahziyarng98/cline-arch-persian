import gi,sys,json,os
gi.require_version("Gtk", "3.0")
gi.require_version("WebKit2", "4.1")
from gi.repository import Gtk,WebKit2,GLib
view=WebKit2.WebView()
win=Gtk.Window();win.set_default_size(1360,750);win.add(view);win.show_all()
def shot():
 view.get_snapshot(WebKit2.SnapshotRegion.FULL_DOCUMENT,WebKit2.SnapshotOptions.NONE,None,done)
 return False
def done(view,result):
 try:
  surf=view.get_snapshot_finish(result);surf.write_to_png(sys.argv[2]);print(json.dumps({"output":sys.argv[2],"width":surf.get_width(),"height":surf.get_height()}))
 except Exception as e: print(type(e).__name__,str(e));sys.exit(1)
 Gtk.main_quit()
def loaded(view,event):
 if event==WebKit2.LoadEvent.FINISHED:GLib.timeout_add(600,shot)
view.connect("load-changed",loaded);view.load_uri("file://"+os.path.abspath(sys.argv[1]))
GLib.timeout_add_seconds(20,lambda: (Gtk.main_quit(),False)[1]);Gtk.main()
