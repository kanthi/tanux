// Plasma runs this file only when applying the desktop layout.
var oldPanels = panels();
var dock = new Panel;
dock.location = "bottom";
dock.alignment = "center";
dock.lengthMode = "fit";
dock.height = 46;
dock.floating = true;
dock.hiding = "none";

function widget(id, section, options) {
    var item = dock.addWidget("org.kde.plasma." + id);
    if (!item) throw new Error("Missing Plasma widget " + id);
    item.currentConfigGroup = [section];
    Object.keys(options).forEach(function (key) {
        item.writeConfig(key, options[key]);
    });
    item.reloadConfig();
}

widget("kickoff", "General", {icon: "cx-toka", useCustomButtonImage: true, customButtonImage: "cx-toka"});

// Resolve installed desktop IDs so a missing browser never leaves a dead launcher.
var pinned = [];
function pin(candidates) {
    for (var i = 0; i < candidates.length; ++i) {
        if (applicationExists(candidates[i])) {
            pinned.push("applications:" + candidates[i]);
            return;
        }
    }
}
pin(["org.kde.discover.desktop", "org.kde.plasmadiscover.desktop"]);
pin(["org.kde.dolphin.desktop"]);
pin(["google-chrome.desktop", "com.google.Chrome.desktop", "org.mozilla.firefox.desktop", "firefox.desktop"]);
pin(["org.kde.konsole.desktop"]);
widget("icontasks", "General", {
    launchers: pinned, maxStripes: 1, iconSpacing: 1, groupingStrategy: 1,
    launchersInGroup: true, showOnlyCurrentDesktop: false
});
widget("systemtray", "General", {
    iconSpacing: 0, scaleIconsToFit: false, showAllItems: false,
    shownItems: ["org.kde.plasma.volume", "org.kde.plasma.networkmanagement", "org.kde.plasma.battery"],
    hiddenItems: ["org.kde.plasma.clipboard", "org.kde.plasma.brightness",
        "org.kde.plasma.bluetooth", "org.kde.plasma.mediacontroller",
        "org.kde.plasma.printmanager", "org.kde.plasma.devicenotifier",
        "org.kde.plasma.keyboardlayout", "org.kde.plasma.vault"]
});
widget("digitalclock", "Appearance", {
    showDate: true, dateFormat: "shortDate", showSeconds: 0, dateDisplayFormat: 0
});
// Leave panels on other monitors intact.
for (var i = 0; i < oldPanels.length; ++i) {
    if (oldPanels[i].screen === dock.screen) oldPanels[i].remove();
}
