// CX Splash optional Plasma 6 desktop layout. The Apps button stays above the pins.
var previous = panels();
var dock = new Panel;
dock.location = "left";
dock.lengthMode = "fit";
dock.alignment = "center";
dock.floating = true;
dock.height = 64;
dock.hiding = "none";

function configure(widget, options) {
    if (!widget) throw new Error("Missing Plasma applet");
    widget.currentConfigGroup = ["General"];
    Object.keys(options).forEach(function (key) {
        widget.writeConfig(key, options[key]);
    });
    widget.reloadConfig();
}

configure(dock.addWidget("org.kde.plasma.kickoff"), {
    icon: "cx-splash",
    useCustomButtonImage: true,
    customButtonImage: "cx-splash"
});

var pinned = [];
function pin(ids) {
    for (var i = 0; i < ids.length; ++i) {
        var id = ids[i] + ".desktop";
        if (applicationExists(id)) {
            pinned.push("applications:" + id);
            break;
        }
    }
}
pin(["org.kde.dolphin"]);
pin(["org.kde.elisa", "org.gnome.Music", "org.kde.amarok"]);
pin(["org.kde.merkuro.calendar", "org.kde.korganizer", "org.gnome.Calendar"]);
pin(["org.kde.gwenview", "org.kde.koko", "org.gnome.Loupe"]);
pin(["org.kde.marknote", "org.kde.kate", "org.kde.kwrite"]);
pin(["org.kde.neochat", "org.gnome.Chats", "org.kde.konversation"]);
pin(["org.kde.konsole", "org.gnome.Console"]);
pin(["org.kde.kmail2", "org.kde.kmail", "org.gnome.Evolution"]);
pin(["org.mozilla.firefox", "firefox", "org.kde.falkon", "org.kde.konqueror"]);
pin(["org.kde.discover", "org.kde.plasmadiscover", "org.kde.ark"]);
pin(["systemsettings", "org.kde.systemsettings"]);

configure(dock.addWidget("org.kde.plasma.icontasks"), {
    launchers: pinned, maxStripes: 1, iconSpacing: 1, groupingStrategy: 1,
    launchersInGroup: true, showOnlyCurrentDesktop: false
});

// A separate tray keeps the app strip clear and leaves notifications accessible.
var statusPanel = new Panel;
statusPanel.location = "top";
statusPanel.alignment = "right";
statusPanel.lengthMode = "fit";
statusPanel.floating = true;
statusPanel.height = 34;
configure(statusPanel.addWidget("org.kde.plasma.systemtray"), {iconSpacing: 1});
statusPanel.addWidget("org.kde.plasma.digitalclock");

for (var j = 0; j < previous.length; ++j) {
    if (previous[j].screen === dock.screen) previous[j].remove();
}
