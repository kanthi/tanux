// Tanux Plasma 6 layout with a slim menu bar and a floating CX Transparent dock.
var old = panels();
for (var i = 0; i < old.length; i++) {
  old[i].remove();
}

// 1. Slim minimal top bar (28px, flush)
var topbar = new Panel;
topbar.location = "top";
topbar.height = 28;
topbar.floating = false;
topbar.opacity = "opaque";
topbar.hiding = "none";

var topMenu = topbar.addWidget("org.kde.plasma.kicker");
topMenu.currentConfigGroup = ["General"];
topMenu.writeConfig("icon", "tanux-logo-symbolic");
topMenu.writeConfig("useCustomButtonImage", true);
topMenu.writeConfig("customButtonImage", "tanux-logo-symbolic");
topMenu.reloadConfig();

topbar.addWidget("org.tanix.activeapp");

var appmenu = topbar.addWidget("org.kde.plasma.appmenu");
appmenu.currentConfigGroup = ["General"];
appmenu.writeConfig("compactView", false);
appmenu.reloadConfig();

topbar.addWidget("org.kde.plasma.panelspacer");

var tray = topbar.addWidget("org.kde.plasma.systemtray");
tray.currentConfigGroup = ["General"];
tray.writeConfig("scaleIconsToFit", false);
tray.writeConfig("iconSize", 1);
tray.writeConfig("iconSpacing", 2);
tray.writeConfig("hiddenItems", [
  "org.kde.plasma.clipboard",
  "org.kde.plasma.devicenotifier",
  "org.kde.plasma.manage-inputmethod",
  "org.kde.plasma.printmanager",
  "org.kde.plasma.vault",
  "org.kde.plasma.keyboardlayout",
  "org.kde.plasma.keyboardindicator",
  "org.kde.plasma.mediacontroller",
  "org.kde.plasma.brightness"
]);
tray.reloadConfig();

topbar.addWidget("org.kde.plasma.marginsseparator");

var clock = topbar.addWidget("org.kde.plasma.digitalclock");
clock.currentConfigGroup = ["Appearance"];
clock.writeConfig("autoFontAndSize", false);
clock.writeConfig("fontFamily", "Inter");
clock.writeConfig("fontSize", 10);
clock.writeConfig("fontWeight", 500);
clock.writeConfig("showDate", true);
clock.writeConfig("showSeconds", 0);
clock.writeConfig("dateDisplayFormat", 1);
clock.writeConfig("dateFormat", "custom");
clock.writeConfig("customDateFormat", "ddd, MMM d  ");
clock.writeConfig("use24hFormat", 2);
clock.reloadConfig();

// Pin the menu action inside the task manager so the launcher follows the
// same icon size, spacing and shrink policy at every panel height.
var dock = new Panel;
dock.location = "bottom";
dock.height = 60;
dock.lengthMode = "fit";
dock.alignment = "center";
dock.floating = true;
dock.opacity = "translucent";
dock.hiding = "dodgewindows";

var tasks = dock.addWidget("org.kde.plasma.icontasks");
tasks.currentConfigGroup = ["General"];
tasks.writeConfig("launchers", [
  "applications:org.tanux.launcher.desktop",
  "applications:org.kde.dolphin.desktop",
  "applications:org.mozilla.firefox.desktop",
  "applications:net.thunderbird.Thunderbird.desktop",
  "applications:org.kde.elisa.desktop",
  "applications:org.kde.gwenview.desktop",
  "applications:org.kde.neochat.desktop",
  "applications:org.kde.merkuro.calendar.desktop",
  "applications:org.kde.marknote.desktop",
  "applications:org.kde.konsole.desktop",
  "applications:org.kde.haruna.desktop",
  "applications:systemsettings.desktop"
]);
tasks.writeConfig("indicateAudioStreams", true);
tasks.writeConfig("middleClickAction", 2);
tasks.writeConfig("iconSpacing", 0);
tasks.writeConfig("maxStripes", 1);
tasks.writeConfig("groupingStrategy", 1);
tasks.writeConfig("launchersInGroup", true);
tasks.writeConfig("showOnlyCurrentDesktop", false);
tasks.reloadConfig();

// 3. Minimalist noir-grain Tanux Aperture 4K wallpaper on all desktops
if (typeof desktopsForActivity === "function") {
  var desktopsArray = desktopsForActivity(currentActivity());
  for (var j = 0; j < desktopsArray.length; j++) {
    var desktop = desktopsArray[j];
    desktop.wallpaperPlugin = "org.kde.image";
    desktop.currentConfigGroup = ["Wallpaper", "org.kde.image", "General"];
    desktop.writeConfig("Image", "file:///usr/share/backgrounds/tanux/tanux-emboss-obsidian-slate.jpg");
    desktop.writeConfig("FillMode", 2);
    desktop.reloadConfig();
  }
}
