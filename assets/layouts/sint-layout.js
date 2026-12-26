// Tanux Sint Plasma 6 layout: authentic macOS Dark Mode menu bar + floating dock
// built strictly from stock KDE Plasma 6 components and pure-QML Tanux widgets.
var old = panels();
for (var i = 0; i < old.length; i++) {
  old[i].remove();
}

// 1. Full-width 26px dark translucent macOS-style top menu bar
var bar = new Panel;
bar.location = "top";
bar.height = 26;
bar.floating = false;
bar.hiding = "none";

var menu = bar.addWidget("org.kde.plasma.kicker");
menu.currentConfigGroup = ["General"];
menu.writeConfig("icon", "tanux-logo");
menu.writeConfig("useCustomButtonImage", true);
menu.writeConfig("customButtonImage", "tanux-logo");
menu.writeConfig("showIconsRootLevel", true);
menu.reloadConfig();

bar.addWidget("org.tanix.activeapp");

var appmenu = bar.addWidget("org.kde.plasma.appmenu");
appmenu.currentConfigGroup = ["General"];
appmenu.writeConfig("compactView", false);
appmenu.reloadConfig();

bar.addWidget("org.kde.plasma.panelspacer");

var tray = bar.addWidget("org.kde.plasma.systemtray");
tray.currentConfigGroup = ["General"];
tray.writeConfig("iconSpacing", 0);
tray.writeConfig("scaleIconsToFit", true);
tray.writeConfig("hiddenItems", [
  "org.kde.plasma.brightness",
  "org.kde.plasma.mediacontroller",
  "org.kde.plasma.clipboard",
  "org.kde.plasma.devicenotifier",
  "org.kde.plasma.manage-inputmethod",
  "org.kde.plasma.printmanager",
  "org.kde.plasma.vault",
  "org.kde.plasma.keyboardlayout",
  "org.kde.plasma.keyboardindicator"
]);
tray.reloadConfig();

bar.addWidget("org.tanix.spotlight");

var clock = bar.addWidget("org.kde.plasma.digitalclock");
clock.currentConfigGroup = ["Appearance"];
clock.writeConfig("autoFontAndSize", false);
clock.writeConfig("fontSize", 10);
clock.writeConfig("fontWeight", 500);
clock.writeConfig("showDate", true);
clock.writeConfig("showSeconds", 0);
clock.writeConfig("dateDisplayFormat", 1);
clock.writeConfig("dateFormat", "custom");
clock.writeConfig("customDateFormat", "ddd MMM d  ");
clock.writeConfig("use24hFormat", 0);
clock.reloadConfig();

// 2. Centered floating macOS-style bottom dock
var dock = new Panel;
dock.location = "bottom";
dock.height = 56;
dock.lengthMode = "fit";
dock.alignment = "center";
dock.floating = true;
dock.hiding = "dodgewindows";

var dash = dock.addWidget("org.kde.plasma.kickoff");
dash.currentConfigGroup = ["General"];
dash.writeConfig("icon", "applications-other");
dash.writeConfig("useCustomButtonImage", true);
dash.writeConfig("customButtonImage", "applications-other");
dash.reloadConfig();

dock.addWidget("org.kde.plasma.marginsseparator");

var tasks = dock.addWidget("org.kde.plasma.icontasks");
tasks.currentConfigGroup = ["General"];
tasks.writeConfig("launchers", [
  "applications:org.kde.dolphin.desktop",
  "applications:org.mozilla.firefox.desktop",
  "applications:org.kde.konsole.desktop",
  "applications:org.kde.kate.desktop",
  "applications:systemsettings.desktop"
]);
tasks.writeConfig("indicateAudioStreams", true);
tasks.writeConfig("middleClickAction", 2);
tasks.writeConfig("iconSpacing", 1);
tasks.writeConfig("maxStripes", 1);
tasks.writeConfig("groupingStrategy", 1);
tasks.writeConfig("launchersInGroup", true);
tasks.writeConfig("showOnlyCurrentDesktop", false);
tasks.reloadConfig();

dock.addWidget("org.kde.plasma.marginsseparator");

var dl = dock.addWidget("org.kde.plasma.folder");
dl.currentConfigGroup = ["General"];
dl.writeConfig("url", "file://" + userDataPath("downloads"));
dl.writeConfig("useCustomIcon", true);
dl.writeConfig("icon", "folder-downloads");
dl.reloadConfig();

dock.addWidget("org.kde.plasma.trash");

// 3. Configure default macOS-dark wallpaper on all desktops
if (typeof desktopsForActivity === "function") {
  var desktopsArray = desktopsForActivity(currentActivity());
  for (var j = 0; j < desktopsArray.length; j++) {
    var desktop = desktopsArray[j];
    desktop.wallpaperPlugin = "org.kde.image";
    desktop.currentConfigGroup = ["Wallpaper", "org.kde.image", "General"];
    desktop.writeConfig("Image", "file:///usr/share/backgrounds/tanux/arctic-aurora.jpg");
    desktop.writeConfig("FillMode", 2);
    desktop.reloadConfig();
  }
}
