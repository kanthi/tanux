// Tanix Kiwi Plasma 6 layout: macOS Tahoe / Liquid Gel desktop built purely
// from stock KDE Plasma 6 widgets (zero external plugins).
//
//   - Slim translucent top global menu bar (26px):
//       Tanix Kiwi menu, active window Global Menu, spacer, System Tray,
//       and single-line Date & Time clock.
//   - Centered floating Liquid Gel pill dock (60px):
//       Full-screen Application Dashboard (Launchpad-style), pinned & running
//       apps, separator, Downloads folder stack, and Trash.
var old = panels();
for (var i = 0; i < old.length; i++) {
  old[i].remove();
}

// 1. Top global menu bar (macOS / Kiwi style)
var bar = new Panel;
bar.location = "top";
bar.height = 28;
bar.floating = false;
bar.hiding = "none";

var menu = bar.addWidget("org.kde.plasma.kicker");
menu.currentConfigGroup = ["General"];
menu.writeConfig("icon", "kiwi-menubar");
menu.writeConfig("useCustomButtonImage", true);
menu.writeConfig("customButtonImage", "kiwi-menubar");
menu.reloadConfig();

bar.addWidget("org.tanix.activeapp");
bar.addWidget("org.tanix.places");
bar.addWidget("org.tanix.tools");

var appmenu = bar.addWidget("org.kde.plasma.appmenu");
appmenu.currentConfigGroup = ["General"];
appmenu.writeConfig("compactView", false);
appmenu.reloadConfig();

bar.addWidget("org.kde.plasma.panelspacer");

var tray = bar.addWidget("org.kde.plasma.systemtray");
tray.currentConfigGroup = ["General"];
tray.writeConfig("iconSpacing", 1);
tray.writeConfig("scaleIconsToFit", false);
tray.writeConfig("hiddenItems", [
  "org.kde.plasma.brightness",
  "org.kde.plasma.mediacontroller"
]);
tray.reloadConfig();

bar.addWidget("org.tanix.spotlight");
bar.addWidget("org.tanix.controlcenter");

var clock = bar.addWidget("org.kde.plasma.digitalclock");
clock.currentConfigGroup = ["Appearance"];
clock.writeConfig("autoFontAndSize", false);
clock.writeConfig("fontSize", 10);
clock.writeConfig("fontWeight", 500);
clock.writeConfig("showDate", true);
clock.writeConfig("dateDisplayFormat", 1);
clock.writeConfig("dateFormat", "custom");
clock.writeConfig("customDateFormat", "ddd MMM d ");
clock.writeConfig("use24hFormat", 0);
clock.reloadConfig();

// 2. Centered floating Liquid Gel dock (Kiwi style)
var dock = new Panel;
dock.location = "bottom";
dock.height = 60;
dock.lengthMode = "fit";
dock.alignment = "center";
dock.floating = true;
dock.hiding = "dodgewindows";

var dash = dock.addWidget("org.kde.plasma.kickerdash");
dash.currentConfigGroup = ["General"];
dash.writeConfig("icon", "com.system76.CosmicAppLibrary");
dash.reloadConfig();

var tasks = dock.addWidget("org.kde.plasma.icontasks");
tasks.currentConfigGroup = ["General"];
tasks.writeConfig("launchers", [
  "applications:org.kde.dolphin.desktop",
  "applications:firefox.desktop",
  "applications:org.kde.konsole.desktop",
  "applications:org.kde.kate.desktop",
  "applications:org.kde.discover.desktop",
  "applications:systemsettings.desktop"
]);
tasks.writeConfig("indicateAudioStreams", true);
tasks.writeConfig("middleClickAction", 2);
tasks.reloadConfig();

dock.addWidget("org.kde.plasma.marginsseparator");

var dl = dock.addWidget("org.kde.plasma.folder");
dl.currentConfigGroup = ["General"];
dl.writeConfig("url", "file://" + userDataPath("downloads"));
dl.writeConfig("useCustomIcon", true);
dl.writeConfig("icon", "folder-downloads");
dl.reloadConfig();

dock.addWidget("org.kde.plasma.trash");

if (typeof desktopsForActivity === "function") {
  var desktopsArray = desktopsForActivity(currentActivity());
  for (var j = 0; j < desktopsArray.length; j++) {
    desktopsArray[j].wallpaperPlugin = "org.kde.image";
  }
}
