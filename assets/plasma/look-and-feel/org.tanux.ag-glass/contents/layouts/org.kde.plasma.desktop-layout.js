// AG Glass Plasma 6 layout: slim top status bar + centered floating bottom dock
var old = panels();
for (var i = 0; i < old.length; i++) {
  old[i].remove();
}

// 1. Slim top status bar
var bar = new Panel;
bar.location = "top";
bar.height = 28;
bar.floating = false;
bar.hiding = "none";

var menu = bar.addWidget("org.kde.plasma.kickoff");
menu.currentConfigGroup = ["General"];
menu.writeConfig("icon", "start-here-kde-plasma-symbolic");
menu.writeConfig("useCustomButtonImage", true);
menu.writeConfig("customButtonImage", "start-here-kde-plasma-symbolic");
menu.reloadConfig();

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
clock.writeConfig("customDateFormat", "ddd, MMM d  ");
clock.reloadConfig();

// 2. Centered floating bottom dock
var dock = new Panel;
dock.location = "bottom";
dock.height = 58;
dock.lengthMode = "fit";
dock.alignment = "center";
dock.floating = true;
dock.hiding = "dodgewindows";

var launcher = dock.addWidget("org.kde.plasma.kickoff");
launcher.currentConfigGroup = ["General"];
launcher.writeConfig("icon", "start-here-kde-plasma");
launcher.writeConfig("useCustomButtonImage", true);
launcher.writeConfig("customButtonImage", "start-here-kde-plasma");
launcher.reloadConfig();

dock.addWidget("org.kde.plasma.marginsseparator");

var tasks = dock.addWidget("org.kde.plasma.icontasks");
tasks.currentConfigGroup = ["General"];
tasks.writeConfig("launchers", [
  "applications:org.kde.dolphin.desktop",
  "applications:org.kde.konsole.desktop",
  "applications:org.mozilla.firefox.desktop",
  "applications:org.kde.kate.desktop",
  "applications:org.kde.plasma-systemmonitor.desktop",
  "applications:systemsettings.desktop"
]);
tasks.writeConfig("iconSpacing", 1);
tasks.writeConfig("maxStripes", 1);
tasks.writeConfig("groupingStrategy", 1);
tasks.writeConfig("launchersInGroup", true);
tasks.reloadConfig();

dock.addWidget("org.kde.plasma.marginsseparator");
dock.addWidget("org.kde.plasma.trash");

// 3. Matching AG Glass wallpaper
if (typeof desktopsForActivity === "function") {
  var desktopsArray = desktopsForActivity(currentActivity());
  for (var j = 0; j < desktopsArray.length; j++) {
    var d = desktopsArray[j];
    d.wallpaperPlugin = "org.kde.image";
    d.currentConfigGroup = ["Wallpaper", "org.kde.image", "General"];
    d.writeConfig("Image", "file:///usr/share/backgrounds/tanux/tanux-ag-glass.jpg");
    d.writeConfig("FillMode", 2);
    d.reloadConfig();
  }
}
