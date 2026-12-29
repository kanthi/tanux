// AGY Flow Plasma 6 Layout — macOS Global Bar + Sonoma Desktop Widgets + Centered macOS-Proportioned Glass Dock
var old = panels();
for (var i = 0; i < old.length; i++) {
  old[i].remove();
}

// 1. macOS-style slim top Global Menu Bar
var bar = new Panel;
bar.location = "top";
bar.height = 28;
bar.floating = false;
bar.hiding = "none";
bar.opacity = "translucent";

var logoMenu = bar.addWidget("org.kde.plasma.kickoff");
logoMenu.currentConfigGroup = ["General"];
logoMenu.writeConfig("icon", "start-here-kde-plasma-symbolic");
logoMenu.writeConfig("useCustomButtonImage", true);
logoMenu.writeConfig("customButtonImage", "start-here-kde-plasma-symbolic");
logoMenu.reloadConfig();

bar.addWidget("org.kde.plasma.appmenu");
bar.addWidget("org.kde.plasma.panelspacer");

var tray = bar.addWidget("org.kde.plasma.systemtray");
tray.currentConfigGroup = ["General"];
tray.writeConfig("iconSpacing", 1);
tray.writeConfig("scaleIconsToFit", true);
tray.reloadConfig();

var clock = bar.addWidget("org.kde.plasma.digitalclock");
clock.currentConfigGroup = ["Appearance"];
clock.writeConfig("showDate", true);
clock.writeConfig("dateDisplayFormat", 1);
clock.writeConfig("dateFormat", "custom");
clock.writeConfig("customDateFormat", "ddd MMM d  ");
clock.reloadConfig();

// 2. Centered floating bottom Liquid Glass dock (macOS ~75% icon-to-dock height ratio)
var dock = new Panel;
dock.location = "bottom";
dock.height = 62;
dock.lengthMode = "fit";
dock.alignment = "center";
dock.floating = true;
dock.hiding = "dodgewindows";
dock.opacity = "translucent";

var launcher = dock.addWidget("org.kde.plasma.kickoff");
launcher.currentConfigGroup = ["General"];
launcher.writeConfig("icon", "start-here-kde-plasma");
launcher.writeConfig("useCustomButtonImage", true);
launcher.writeConfig("customButtonImage", "start-here-kde-plasma");
launcher.reloadConfig();

var tasks = dock.addWidget("org.kde.plasma.icontasks");
tasks.currentConfigGroup = ["General"];
tasks.writeConfig("launchers", [
  "applications:org.kde.dolphin.desktop",
  "applications:org.kde.konsole.desktop",
  "applications:org.mozilla.firefox.desktop",
  "applications:org.kde.kate.desktop",
  "applications:systemsettings.desktop",
  "applications:org.kde.discover.desktop",
  "applications:org.kde.plasma-systemmonitor.desktop",
  "applications:org.kde.elisa.desktop"
]);
tasks.writeConfig("iconSpacing", 0);
tasks.writeConfig("maxStripes", 1);
tasks.writeConfig("groupingStrategy", 1);
tasks.writeConfig("launchersInGroup", true);
tasks.reloadConfig();

// macOS-style vertical divider separating Apps from Downloads & Trash
dock.addWidget("org.kde.plasma.marginsseparator");

var downloads = dock.addWidget("org.kde.plasma.folder");
downloads.currentConfigGroup = ["General"];
downloads.writeConfig("url", "file://$HOME/Downloads");
downloads.writeConfig("icon", "folder-downloads");
downloads.writeConfig("useCustomIcon", true);
downloads.reloadConfig();

dock.addWidget("org.kde.plasma.trash");

// 3. Sonoma-style Glass Desktop Telemetry Widgets + Dusk 4K Wallpaper
if (typeof desktopsForActivity === "function") {
  var desktopsArray = desktopsForActivity(currentActivity());
  for (var j = 0; j < desktopsArray.length; j++) {
    var d = desktopsArray[j];
    d.wallpaperPlugin = "org.kde.image";
    d.currentConfigGroup = ["Wallpaper", "org.kde.image", "General"];
    d.writeConfig("Image", "file:///usr/share/backgrounds/tanux/tanux-agy-flow-dusk.jpg");
    d.writeConfig("FillMode", 2);
    d.reloadConfig();

    // Place Sonoma-style AGY Flow desktop widgets at top-left on primary desktop
    if (j === 0) {
      d.addWidget("org.tanux.agyflow.widgets", 24, 48, 244, 198);
    }
  }
}
