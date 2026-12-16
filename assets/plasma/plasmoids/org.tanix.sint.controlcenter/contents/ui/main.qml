import QtQuick
import QtQuick.Layouts
import org.kde.plasma.plasmoid
import org.kde.plasma.components as PlasmaComponents
import org.kde.kirigami as Kirigami
import org.kde.plasma.plasma5support as Plasma5Support

PlasmoidItem {
    id: root

    property string netStatus: "Connected"
    property bool netConnected: true
    property string btStatus: "Off"
    property bool btOn: false
    property bool dndOn: false
    property bool nightOn: false
    property bool lightTheme: false
    property int volumePct: 75
    property bool volumeMuted: false
    property int brightnessPct: 85
    property int batteryPct: -1
    property string sinkDesc: "Built-in Audio"
    property color accentColor: "#3584e4"

    property bool showSettingsPage: false
    property string settingsFilter: ""
    property bool draggingVolume: false
    property bool draggingBrightness: false

    switchWidth: Kirigami.Units.gridUnit * 12
    switchHeight: Kirigami.Units.gridUnit * 12

    toolTipMainText: "Control Center"
    toolTipSubText: netStatus + " • Volume " + volumePct + "%"

    Plasma5Support.DataSource {
        id: execSource
        engine: "executable"
        connectedSources: []
        onNewData: function(sourceName, data) {
            var out = (data["stdout"] || "").trim()
            if (sourceName.indexOf("tanix-cc-helper status") === 0 && out.length > 0) {
                try {
                    var st = JSON.parse(out)
                    root.netStatus = st.netStatus || "Disconnected"
                    root.netConnected = !!st.netConnected
                    root.btStatus = st.btStatus || "Off"
                    root.btOn = !!st.btOn
                    root.dndOn = !!st.dndOn
                    root.nightOn = !!st.nightOn
                    root.lightTheme = !!st.lightTheme
                    if (typeof st.batteryPct === "number") {
                        root.batteryPct = st.batteryPct
                    }
                    if (st.sinkDesc && st.sinkDesc.length > 0) {
                        root.sinkDesc = st.sinkDesc
                    }
                    if (st.accentHex && st.accentHex.length > 0) {
                        root.accentColor = st.accentHex
                    }
                    if (!root.draggingVolume && typeof st.volumePct === "number") {
                        root.volumePct = st.volumePct
                    }
                    root.volumeMuted = !!st.volumeMuted
                    if (!root.draggingBrightness && typeof st.brightnessPct === "number") {
                        root.brightnessPct = st.brightnessPct
                    }
                } catch (e) {
                }
            }
            disconnectSource(sourceName)
        }
        function run(cmd) {
            connectSource(cmd)
        }
    }

    function refreshStatus() {
        execSource.run("tanix-cc-helper status")
    }

    function runAction(args) {
        execSource.run("tanix-cc-helper " + args)
        refreshDelay.restart()
    }

    Timer {
        id: refreshDelay
        interval: 350
        repeat: false
        onTriggered: root.refreshStatus()
    }

    Timer {
        id: pollTimer
        interval: 3000
        repeat: true
        running: root.expanded
        onTriggered: root.refreshStatus()
    }

    onExpandedChanged: {
        if (expanded) {
            showSettingsPage = false
            refreshStatus()
        }
    }

    Component.onCompleted: refreshStatus()

    // Compact monochrome dual-switch icon aligned with tray & single-line clock
    compactRepresentation: Item {
        Layout.minimumWidth: 22
        Layout.preferredWidth: 22
        Layout.fillHeight: true

        Rectangle {
            anchors.centerIn: parent
            width: 22
            height: Math.min(parent.height - 2, 20)
            radius: 5
            color: compactMouse.containsMouse || root.expanded
                ? Qt.rgba(1, 1, 1, 0.12)
                : "transparent"
        }

        Column {
            anchors.centerIn: parent
            spacing: 2
            Rectangle {
                width: 14
                height: 5.5
                radius: 2.75
                color: "transparent"
                border.width: 1.25
                border.color: Kirigami.Theme.textColor
                antialiasing: true
                Rectangle {
                    width: 3.5; height: 3.5; radius: 1.75
                    anchors.verticalCenter: parent.verticalCenter
                    anchors.left: parent.left; anchors.leftMargin: 1.5
                    color: Kirigami.Theme.textColor
                }
            }
            Rectangle {
                width: 14
                height: 5.5
                radius: 2.75
                color: Kirigami.Theme.textColor
                opacity: 0.92
                antialiasing: true
                Rectangle {
                    width: 3.5; height: 3.5; radius: 1.75
                    anchors.verticalCenter: parent.verticalCenter
                    anchors.right: parent.right; anchors.rightMargin: 1.5
                    color: Kirigami.Theme.backgroundColor
                }
            }
        }

        MouseArea {
            id: compactMouse
            anchors.fill: parent
            hoverEnabled: true
            cursorShape: Qt.PointingHandCursor
            onClicked: root.expanded = !root.expanded
        }
    }

    // Reusable split capsule pill component matching Sint Control Center
    component SplitPill: Rectangle {
        id: pill
        property string title: ""
        property string subtitle: ""
        property string iconName: "preferences-system"
        property bool active: false
        signal mainClicked()
        signal detailClicked()

        Layout.fillWidth: true
        Layout.preferredHeight: 46
        radius: 23
        color: pill.active
            ? popupRoot.accentColor
            : (mainArea.containsMouse || detailArea.containsMouse ? popupRoot.pillHover : popupRoot.pillOff)
        border.width: 1
        border.color: pill.active ? Qt.rgba(1, 1, 1, 0.14) : popupRoot.cardBorder

        RowLayout {
            anchors.fill: parent
            anchors.leftMargin: 6
            anchors.rightMargin: 6
            spacing: 8

            Item {
                Layout.fillWidth: true
                Layout.fillHeight: true

                RowLayout {
                    anchors.fill: parent
                    spacing: 8

                    Rectangle {
                        width: 32; height: 32; radius: 16
                        color: pill.active ? Qt.rgba(1, 1, 1, 0.22) : popupRoot.circleOff
                        Kirigami.Icon {
                            anchors.centerIn: parent
                            width: 16; height: 16
                            source: pill.iconName
                            color: pill.active ? "#ffffff" : popupRoot.primaryText
                            isMask: true
                        }
                    }

                    ColumnLayout {
                        Layout.fillWidth: true
                        spacing: 0
                        PlasmaComponents.Label {
                            text: pill.title
                            font.bold: true
                            font.pixelSize: 12
                            color: pill.active ? "#ffffff" : popupRoot.primaryText
                            elide: Text.ElideRight
                            Layout.fillWidth: true
                        }
                        PlasmaComponents.Label {
                            text: pill.subtitle
                            font.pixelSize: 10
                            color: pill.active ? Qt.rgba(1, 1, 1, 0.85) : popupRoot.subText
                            elide: Text.ElideRight
                            Layout.fillWidth: true
                        }
                    }
                }

                MouseArea {
                    id: mainArea
                    anchors.fill: parent
                    hoverEnabled: true
                    cursorShape: Qt.PointingHandCursor
                    onClicked: pill.mainClicked()
                }
            }

            Rectangle {
                width: 1
                Layout.fillHeight: true
                Layout.topMargin: 9
                Layout.bottomMargin: 9
                color: pill.active ? Qt.rgba(1, 1, 1, 0.25) : popupRoot.dividerColor
            }

            Item {
                width: 22
                Layout.fillHeight: true
                Kirigami.Icon {
                    anchors.centerIn: parent
                    width: 12; height: 12
                    source: "go-next"
                    color: pill.active ? "#ffffff" : popupRoot.subText
                    isMask: true
                }
                MouseArea {
                    id: detailArea
                    anchors.fill: parent
                    hoverEnabled: true
                    cursorShape: Qt.PointingHandCursor
                    onClicked: pill.detailClicked()
                }
            }
        }
    }

    // Matte obsidian Control Center + embedded Quick Settings list
    fullRepresentation: Rectangle {
        id: popupRoot
        Layout.minimumWidth: 348
        Layout.minimumHeight: 422
        Layout.preferredWidth: 348
        Layout.preferredHeight: 422
        radius: 16
        color: root.lightTheme ? "#f3f4f6" : "#17191f"
        border.width: 1
        border.color: root.lightTheme ? "#d1d5db" : "#2c313b"

        readonly property color accentColor: root.accentColor
        readonly property color primaryText: root.lightTheme ? "#111827" : "#f3f4f6"
        readonly property color subText: root.lightTheme ? "#6b7280" : "#9ca3af"
        readonly property color pillOff: root.lightTheme ? "#e5e7eb" : "#252932"
        readonly property color pillHover: root.lightTheme ? "#d1d5db" : "#2e3340"
        readonly property color circleOff: root.lightTheme ? "#d1d5db" : "#323743"
        readonly property color groupCard: root.lightTheme ? "#e5e7eb" : "#20232b"
        readonly property color cardBorder: root.lightTheme ? "#d1d5db" : "#2d323d"
        readonly property color dividerColor: root.lightTheme ? "#cbd5e1" : "#323743"

        // View 1: Main Control Center matte card
        ColumnLayout {
            anchors.fill: parent
            anchors.margins: 12
            spacing: 10
            visible: !root.showSettingsPage

            // Top Battery + System Actions Strip
            RowLayout {
                Layout.fillWidth: true
                Layout.preferredHeight: 28
                spacing: 6

                RowLayout {
                    spacing: 5
                    Kirigami.Icon {
                        width: 15; height: 15
                        source: "battery-full"
                        color: popupRoot.primaryText
                        isMask: true
                        visible: root.batteryPct >= 0
                    }
                    PlasmaComponents.Label {
                        text: root.batteryPct >= 0 ? (root.batteryPct + "%") : "AC Power"
                        font.pixelSize: 12
                        font.weight: Font.Medium
                        color: popupRoot.primaryText
                    }
                }

                Item { Layout.fillWidth: true }

                Repeater {
                    model: [
                        { icon: "accessories-screenshot-symbolic", tip: "Screenshot", act: "open-screenshot", bg: false },
                        { icon: "preferences-system-symbolic", tip: "Quick Settings", act: "page-settings", bg: false },
                        { icon: "system-lock-screen-symbolic", tip: "Lock Screen", act: "lock-screen", bg: false },
                        { icon: "system-log-out-symbolic", tip: "Log Out", act: "logout", bg: false },
                        { icon: "system-shutdown-symbolic", tip: "Power Off", act: "poweroff", bg: true }
                    ]
                    Rectangle {
                        width: 26; height: 26; radius: 13
                        color: modelData.bg
                            ? (actArea.containsMouse ? "#383d4a" : "#2a2e38")
                            : (actArea.containsMouse ? popupRoot.pillOff : "transparent")
                        Kirigami.Icon {
                            anchors.centerIn: parent
                            width: 14; height: 14
                            source: modelData.icon
                            color: popupRoot.primaryText
                            isMask: true
                        }
                        MouseArea {
                            id: actArea
                            anchors.fill: parent
                            hoverEnabled: true
                            cursorShape: Qt.PointingHandCursor
                            onClicked: {
                                if (modelData.act === "page-settings") {
                                    root.showSettingsPage = true
                                } else {
                                    root.runAction(modelData.act)
                                    root.expanded = false
                                }
                            }
                        }
                    }
                }
            }

            // 2-Column Split Capsule Grid
            GridLayout {
                Layout.fillWidth: true
                columns: 2
                columnSpacing: 8
                rowSpacing: 8

                SplitPill {
                    title: "Network"
                    subtitle: root.netStatus
                    iconName: root.netConnected ? "network-wireless-connected-100" : "network-wireless-disconnected"
                    active: root.netConnected
                    onMainClicked: root.runAction("open-network")
                    onDetailClicked: { root.runAction("open-network"); root.expanded = false }
                }

                SplitPill {
                    title: "Bluetooth"
                    subtitle: root.btStatus
                    iconName: "network-bluetooth"
                    active: root.btOn
                    onMainClicked: { root.btOn = !root.btOn; root.runAction("toggle-bt") }
                    onDetailClicked: { root.runAction("open-settings"); root.expanded = false }
                }

                SplitPill {
                    title: "Dark Style"
                    subtitle: root.lightTheme ? "Off" : "On"
                    iconName: "weather-clear-night"
                    active: !root.lightTheme
                    onMainClicked: { root.lightTheme = !root.lightTheme; root.runAction("toggle-theme") }
                    onDetailClicked: { root.runAction("open-settings"); root.expanded = false }
                }

                SplitPill {
                    title: "Night Light"
                    subtitle: root.nightOn ? "On" : "Off"
                    iconName: "redshift-status-on"
                    active: root.nightOn
                    onMainClicked: { root.nightOn = !root.nightOn; root.runAction("toggle-night") }
                    onDetailClicked: { root.runAction("open-display"); root.expanded = false }
                }

                SplitPill {
                    title: "Audio"
                    subtitle: root.volumeMuted ? "Muted" : root.sinkDesc
                    iconName: root.volumeMuted ? "audio-volume-muted" : "audio-volume-high"
                    active: !root.volumeMuted
                    onMainClicked: { root.volumeMuted = !root.volumeMuted; root.runAction("toggle-mute") }
                    onDetailClicked: { root.runAction("open-audio"); root.expanded = false }
                }

                SplitPill {
                    title: "Do Not Disturb"
                    subtitle: root.dndOn ? "On" : "Off"
                    iconName: root.dndOn ? "notifications-disabled" : "notifications"
                    active: root.dndOn
                    onMainClicked: { root.dndOn = !root.dndOn; root.runAction("toggle-dnd") }
                    onDetailClicked: { root.runAction("open-settings"); root.expanded = false }
                }
            }

            // Accent Color Quick Strip
            RowLayout {
                Layout.fillWidth: true
                spacing: 6
                PlasmaComponents.Label {
                    text: "Accent"
                    font.pixelSize: 11
                    color: popupRoot.subText
                }
                Item { Layout.fillWidth: true }
                Repeater {
                    model: [
                        { hex: "#3584e4", rgb: "53,132,228" },
                        { hex: "#2aa198", rgb: "42,161,152" },
                        { hex: "#2eb864", rgb: "46,184,100" },
                        { hex: "#e5a50a", rgb: "229,165,10" },
                        { hex: "#e66100", rgb: "230,97,0" },
                        { hex: "#e01b24", rgb: "224,27,36" },
                        { hex: "#d64a8c", rgb: "214,74,140" },
                        { hex: "#9141ac", rgb: "145,65,172" }
                    ]
                    Rectangle {
                        width: 16; height: 16; radius: 8
                        color: modelData.hex
                        border.width: Qt.colorEqual(root.accentColor, modelData.hex) ? 2 : 0
                        border.color: popupRoot.primaryText
                        MouseArea {
                            anchors.fill: parent
                            cursorShape: Qt.PointingHandCursor
                            onClicked: {
                                root.accentColor = modelData.hex
                                root.runAction("set-accent " + modelData.rgb)
                            }
                        }
                    }
                }
            }

            // Grouped Sliders Card (#20232B)
            Rectangle {
                Layout.fillWidth: true
                Layout.fillHeight: true
                radius: 12
                color: popupRoot.groupCard
                border.width: 1
                border.color: popupRoot.cardBorder

                ColumnLayout {
                    anchors.fill: parent
                    spacing: 0

                    // Volume Row
                    RowLayout {
                        Layout.fillWidth: true
                        Layout.fillHeight: true
                        Layout.leftMargin: 12
                        Layout.rightMargin: 12
                        spacing: 10
                        Kirigami.Icon {
                            width: 16; height: 16
                            source: root.volumeMuted ? "audio-volume-muted" : "audio-volume-high"
                            color: popupRoot.primaryText
                            isMask: true
                            MouseArea {
                                anchors.fill: parent
                                cursorShape: Qt.PointingHandCursor
                                onClicked: root.runAction("toggle-mute")
                            }
                        }
                        PlasmaComponents.Slider {
                            Layout.fillWidth: true
                            from: 0; to: 100; stepSize: 1
                            value: root.volumePct
                            onPressedChanged: root.draggingVolume = pressed
                            onMoved: {
                                root.volumePct = Math.round(value)
                                root.runAction("set-volume " + root.volumePct)
                            }
                        }
                    }

                    Rectangle { Layout.fillWidth: true; height: 1; color: popupRoot.dividerColor }

                    // Output Device Row
                    RowLayout {
                        Layout.fillWidth: true
                        Layout.preferredHeight: 34
                        Layout.leftMargin: 12
                        Layout.rightMargin: 12
                        spacing: 8
                        Kirigami.Icon {
                            width: 15; height: 15
                            source: "audio-volume-medium"
                            color: popupRoot.primaryText
                            isMask: true
                        }
                        PlasmaComponents.Label {
                            text: root.sinkDesc
                            font.pixelSize: 12
                            color: popupRoot.primaryText
                            elide: Text.ElideRight
                            Layout.fillWidth: true
                        }
                        Kirigami.Icon {
                            width: 12; height: 12
                            source: "go-next"
                            color: popupRoot.subText
                            isMask: true
                        }
                        MouseArea {
                            anchors.fill: parent
                            cursorShape: Qt.PointingHandCursor
                            onClicked: { root.runAction("open-audio"); root.expanded = false }
                        }
                    }

                    Rectangle { Layout.fillWidth: true; height: 1; color: popupRoot.dividerColor }

                    // Display Brightness Row
                    RowLayout {
                        Layout.fillWidth: true
                        Layout.fillHeight: true
                        Layout.leftMargin: 12
                        Layout.rightMargin: 12
                        spacing: 10
                        Kirigami.Icon {
                            width: 16; height: 16
                            source: "brightness-high"
                            color: popupRoot.primaryText
                            isMask: true
                        }
                        PlasmaComponents.Slider {
                            Layout.fillWidth: true
                            from: 5; to: 100; stepSize: 1
                            value: root.brightnessPct
                            onPressedChanged: root.draggingBrightness = pressed
                            onMoved: {
                                root.brightnessPct = Math.round(value)
                                root.runAction("set-brightness " + root.brightnessPct)
                            }
                        }
                        PlasmaComponents.Label {
                            text: root.brightnessPct + "%"
                            font.pixelSize: 11
                            color: popupRoot.subText
                        }
                    }
                }
            }
        }

        // View 2: Quick Settings Drill-down (< Settings + search bar + rows)
        ColumnLayout {
            anchors.fill: parent
            anchors.margins: 12
            spacing: 8
            visible: root.showSettingsPage

            RowLayout {
                Layout.fillWidth: true
                spacing: 8
                Rectangle {
                    width: 24; height: 24; radius: 12
                    color: backArea.containsMouse ? popupRoot.pillOff : "transparent"
                    Kirigami.Icon {
                        anchors.centerIn: parent
                        width: 14; height: 14
                        source: "go-previous"
                        color: popupRoot.primaryText
                        isMask: true
                    }
                    MouseArea {
                        id: backArea
                        anchors.fill: parent
                        hoverEnabled: true
                        cursorShape: Qt.PointingHandCursor
                        onClicked: root.showSettingsPage = false
                    }
                }
                PlasmaComponents.Label {
                    text: "Settings"
                    font.bold: true
                    font.pixelSize: 15
                    color: popupRoot.primaryText
                }
                Item { Layout.fillWidth: true }
            }

            PlasmaComponents.TextField {
                Layout.fillWidth: true
                placeholderText: "Search settings…"
                text: root.settingsFilter
                onTextChanged: root.settingsFilter = text
            }

            ListView {
                Layout.fillWidth: true
                Layout.fillHeight: true
                clip: true
                spacing: 2
                model: [
                    { label: "Network", icon: "network-wireless-connected-100-symbolic", act: "open-network" },
                    { label: "Displays", icon: "video-display-symbolic", act: "open-display" },
                    { label: "Sound", icon: "audio-volume-high-symbolic", act: "open-audio" },
                    { label: "Power & Battery", icon: "battery-full-symbolic", act: "open-power" },
                    { label: "About This System", icon: "help-about-symbolic", act: "open-about" },
                    { label: "All System Settings…", icon: "preferences-system-symbolic", act: "open-settings" }
                ]
                delegate: Rectangle {
                    readonly property bool match: root.settingsFilter.length === 0
                        || modelData.label.toLowerCase().indexOf(root.settingsFilter.toLowerCase()) >= 0
                    width: ListView.view.width
                    height: match ? 36 : 0
                    visible: match
                    radius: 8
                    color: rowHover.containsMouse ? popupRoot.pillOff : "transparent"

                    RowLayout {
                        anchors.fill: parent
                        anchors.leftMargin: 10
                        anchors.rightMargin: 10
                        spacing: 10
                        Kirigami.Icon {
                            width: 16; height: 16
                            source: modelData.icon
                            color: popupRoot.primaryText
                            isMask: true
                        }
                        PlasmaComponents.Label {
                            text: modelData.label
                            font.pixelSize: 13
                            color: popupRoot.primaryText
                            Layout.fillWidth: true
                        }
                        Kirigami.Icon {
                            width: 12; height: 12
                            source: "go-next"
                            color: popupRoot.subText
                            isMask: true
                        }
                    }

                    MouseArea {
                        id: rowHover
                        anchors.fill: parent
                        hoverEnabled: true
                        cursorShape: Qt.PointingHandCursor
                        onClicked: {
                            root.runAction(modelData.act)
                            root.expanded = false
                        }
                    }
                }
            }
        }
    }
}
