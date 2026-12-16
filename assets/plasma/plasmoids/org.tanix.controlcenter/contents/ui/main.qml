import QtQuick
import QtQuick.Layouts
import org.kde.plasma.plasmoid
import org.kde.plasma.components as PlasmaComponents
import org.kde.kirigami as Kirigami
import org.kde.plasma.plasma5support as Plasma5Support

PlasmoidItem {
    id: root

    // Live state populated by tanix-cc-helper (stock Plasma/systemd/PipeWire/NM/MPRIS)
    property string netStatus: "Connected"
    property bool netConnected: true
    property string btStatus: "Unavailable"
    property bool btOn: false
    property bool dndOn: false
    property bool nightOn: false
    property bool lightTheme: false
    property int volumePct: 75
    property bool volumeMuted: false
    property int brightnessPct: 80
    property string mediaTitle: "Not Playing"
    property string mediaArtist: "No active media"
    property bool mediaPlaying: false
    property string mediaArt: ""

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
                    root.btStatus = st.btStatus || "Unavailable"
                    root.btOn = !!st.btOn
                    root.dndOn = !!st.dndOn
                    root.nightOn = !!st.nightOn
                    root.lightTheme = !!st.lightTheme
                    if (!root.draggingVolume && typeof st.volumePct === "number") {
                        root.volumePct = st.volumePct
                    }
                    root.volumeMuted = !!st.volumeMuted
                    if (!root.draggingBrightness && typeof st.brightnessPct === "number") {
                        root.brightnessPct = st.brightnessPct
                    }
                    root.mediaTitle = st.mediaTitle || "Not Playing"
                    root.mediaArtist = st.mediaArtist || "No active media"
                    root.mediaPlaying = !!st.mediaPlaying
                    root.mediaArt = st.mediaArt || ""
                } catch (e) {
                    // Ignore transient partial stdout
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
            refreshStatus()
        }
    }

    Component.onCompleted: refreshStatus()

    // Compact icon in the top bar (macOS / Kiwi dual toggle switches icon)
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
                ? Qt.rgba(1, 1, 1, 0.14)
                : "transparent"
        }

        Column {
            anchors.centerIn: parent
            spacing: 2
            // Top switch pill
            Rectangle {
                width: 14
                height: 5.5
                radius: 2.75
                color: "transparent"
                border.width: 1.25
                border.color: Kirigami.Theme.textColor
                antialiasing: true
                Rectangle {
                    width: 3.5
                    height: 3.5
                    radius: 1.75
                    anchors.verticalCenter: parent.verticalCenter
                    anchors.left: parent.left
                    anchors.leftMargin: 1.5
                    color: Kirigami.Theme.textColor
                }
            }
            // Bottom switch pill
            Rectangle {
                width: 14
                height: 5.5
                radius: 2.75
                color: Kirigami.Theme.textColor
                opacity: 0.92
                antialiasing: true
                Rectangle {
                    width: 3.5
                    height: 3.5
                    radius: 1.75
                    anchors.verticalCenter: parent.verticalCenter
                    anchors.right: parent.right
                    anchors.rightMargin: 1.5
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

    // Full Control Center popup (frosted Liquid Gel cards)
    fullRepresentation: Item {
        id: popupRoot
        Layout.minimumWidth: 344
        Layout.minimumHeight: 432
        Layout.preferredWidth: 344
        Layout.preferredHeight: 432

        readonly property color cardFill: root.lightTheme
            ? Qt.rgba(1, 1, 1, 0.56)
            : Qt.rgba(1, 1, 1, 0.10)
        readonly property color cardBorder: root.lightTheme
            ? Qt.rgba(0, 0, 0, 0.10)
            : Qt.rgba(1, 1, 1, 0.22)
        readonly property color primaryText: root.lightTheme ? "#1d1d1f" : "#f5f5f7"
        readonly property color subText: root.lightTheme ? "#55555c" : "#d0d4de"
        readonly property color accentBlue: "#0a84ff"
        readonly property color mutedCircle: root.lightTheme
            ? Qt.rgba(0, 0, 0, 0.10)
            : Qt.rgba(1, 1, 1, 0.16)

        ColumnLayout {
            anchors.fill: parent
            anchors.margins: 12
            spacing: 10

            // Top 2-column grid: Left (Network/BT/Settings), Right (DND + Night/Theme)
            RowLayout {
                Layout.fillWidth: true
                Layout.preferredHeight: 176
                spacing: 10

                // Left tall card: Network, Bluetooth, Settings
                Rectangle {
                    Layout.fillWidth: true
                    Layout.fillHeight: true
                    Layout.preferredWidth: 165
                    radius: 16
                    color: popupRoot.cardFill
                    border.width: 1
                    border.color: popupRoot.cardBorder

                    ColumnLayout {
                        anchors.fill: parent
                        anchors.margins: 11
                        spacing: 8

                        // Network row
                        RowLayout {
                            Layout.fillWidth: true
                            spacing: 9
                            Rectangle {
                                width: 32; height: 32; radius: 16
                                color: root.netConnected ? popupRoot.accentBlue : popupRoot.mutedCircle
                                Kirigami.Icon {
                                    anchors.centerIn: parent
                                    width: 17; height: 17
                                    source: root.netConnected ? "network-wired-activated" : "network-wireless-disconnected"
                                    color: "#ffffff"
                                    isMask: true
                                }
                            }
                            ColumnLayout {
                                Layout.fillWidth: true
                                spacing: 0
                                PlasmaComponents.Label {
                                    text: "Network"
                                    font.bold: true
                                    font.pixelSize: 13
                                    color: popupRoot.primaryText
                                    elide: Text.ElideRight
                                    Layout.fillWidth: true
                                }
                                PlasmaComponents.Label {
                                    text: root.netStatus
                                    font.pixelSize: 11
                                    color: popupRoot.subText
                                    elide: Text.ElideRight
                                    Layout.fillWidth: true
                                }
                            }
                            MouseArea {
                                anchors.fill: parent
                                cursorShape: Qt.PointingHandCursor
                                onClicked: root.runAction("open-network")
                            }
                        }

                        // Bluetooth row
                        RowLayout {
                            Layout.fillWidth: true
                            spacing: 9
                            Rectangle {
                                width: 32; height: 32; radius: 16
                                color: root.btOn ? popupRoot.accentBlue : popupRoot.mutedCircle
                                Kirigami.Icon {
                                    anchors.centerIn: parent
                                    width: 17; height: 17
                                    source: "network-bluetooth"
                                    color: "#ffffff"
                                    isMask: true
                                }
                            }
                            ColumnLayout {
                                Layout.fillWidth: true
                                spacing: 0
                                PlasmaComponents.Label {
                                    text: "Bluetooth"
                                    font.bold: true
                                    font.pixelSize: 13
                                    color: popupRoot.primaryText
                                    elide: Text.ElideRight
                                    Layout.fillWidth: true
                                }
                                PlasmaComponents.Label {
                                    text: root.btStatus
                                    font.pixelSize: 11
                                    color: popupRoot.subText
                                    elide: Text.ElideRight
                                    Layout.fillWidth: true
                                }
                            }
                            MouseArea {
                                anchors.fill: parent
                                cursorShape: Qt.PointingHandCursor
                                onClicked: root.runAction("toggle-bt")
                            }
                        }

                        // Settings row
                        RowLayout {
                            Layout.fillWidth: true
                            spacing: 9
                            Rectangle {
                                width: 32; height: 32; radius: 16
                                color: popupRoot.accentBlue
                                Kirigami.Icon {
                                    anchors.centerIn: parent
                                    width: 17; height: 17
                                    source: "preferences-system-symbolic"
                                    color: "#ffffff"
                                    isMask: true
                                }
                            }
                            ColumnLayout {
                                Layout.fillWidth: true
                                spacing: 0
                                PlasmaComponents.Label {
                                    text: "Settings"
                                    font.bold: true
                                    font.pixelSize: 13
                                    color: popupRoot.primaryText
                                    elide: Text.ElideRight
                                    Layout.fillWidth: true
                                }
                                PlasmaComponents.Label {
                                    text: "System Settings"
                                    font.pixelSize: 11
                                    color: popupRoot.subText
                                    elide: Text.ElideRight
                                    Layout.fillWidth: true
                                }
                            }
                            MouseArea {
                                anchors.fill: parent
                                cursorShape: Qt.PointingHandCursor
                                onClicked: {
                                    root.runAction("open-settings")
                                    root.expanded = false
                                }
                            }
                        }
                    }
                }

                // Right column: Do Not Disturb + (Night Color | Light/Dark Theme)
                ColumnLayout {
                    Layout.fillWidth: true
                    Layout.fillHeight: true
                    Layout.preferredWidth: 145
                    spacing: 10

                    // Do Not Disturb card
                    Rectangle {
                        Layout.fillWidth: true
                        Layout.preferredHeight: 82
                        radius: 16
                        color: root.dndOn ? Qt.rgba(0.35, 0.34, 0.84, 0.35) : popupRoot.cardFill
                        border.width: 1
                        border.color: popupRoot.cardBorder

                        RowLayout {
                            anchors.fill: parent
                            anchors.margins: 12
                            spacing: 10
                            Rectangle {
                                width: 32; height: 32; radius: 16
                                color: root.dndOn ? "#5e5ce6" : popupRoot.accentBlue
                                Kirigami.Icon {
                                    anchors.centerIn: parent
                                    width: 17; height: 17
                                    source: root.dndOn ? "notifications-disabled" : "notification-inactive"
                                    color: "#ffffff"
                                    isMask: true
                                }
                            }
                            PlasmaComponents.Label {
                                text: "Do Not\nDisturb"
                                font.bold: true
                                font.pixelSize: 13
                                lineHeight: 1.1
                                color: popupRoot.primaryText
                                Layout.fillWidth: true
                            }
                        }

                        MouseArea {
                            anchors.fill: parent
                            cursorShape: Qt.PointingHandCursor
                            onClicked: {
                                root.dndOn = !root.dndOn
                                root.runAction("toggle-dnd")
                            }
                        }
                    }

                    // Bottom pair: Night Color & Light/Dark Theme
                    RowLayout {
                        Layout.fillWidth: true
                        Layout.fillHeight: true
                        spacing: 10

                        // Night Color tile
                        Rectangle {
                            Layout.fillWidth: true
                            Layout.fillHeight: true
                            radius: 16
                            color: root.nightOn ? Qt.rgba(1.0, 0.62, 0.04, 0.28) : popupRoot.cardFill
                            border.width: 1
                            border.color: popupRoot.cardBorder

                            ColumnLayout {
                                anchors.centerIn: parent
                                spacing: 4
                                Kirigami.Icon {
                                    Layout.alignment: Qt.AlignHCenter
                                    width: 20; height: 20
                                    source: root.nightOn ? "redshift-status-on" : "redshift-status-off"
                                    color: root.nightOn ? "#ff9f0a" : popupRoot.primaryText
                                    isMask: true
                                }
                                PlasmaComponents.Label {
                                    Layout.alignment: Qt.AlignHCenter
                                    horizontalAlignment: Text.AlignHCenter
                                    text: "Night\nColor"
                                    font.pixelSize: 11
                                    lineHeight: 1.05
                                    color: popupRoot.primaryText
                                }
                            }

                            MouseArea {
                                anchors.fill: parent
                                cursorShape: Qt.PointingHandCursor
                                onClicked: {
                                    root.nightOn = !root.nightOn
                                    root.runAction("toggle-night")
                                }
                            }
                        }

                        // Light / Dark Theme tile
                        Rectangle {
                            Layout.fillWidth: true
                            Layout.fillHeight: true
                            radius: 16
                            color: root.lightTheme ? Qt.rgba(0.04, 0.52, 1.0, 0.24) : popupRoot.cardFill
                            border.width: 1
                            border.color: popupRoot.cardBorder

                            ColumnLayout {
                                anchors.centerIn: parent
                                spacing: 4
                                Kirigami.Icon {
                                    Layout.alignment: Qt.AlignHCenter
                                    width: 20; height: 20
                                    source: root.lightTheme ? "brightness-high" : "weather-clear-night"
                                    color: popupRoot.primaryText
                                    isMask: true
                                }
                                PlasmaComponents.Label {
                                    Layout.alignment: Qt.AlignHCenter
                                    horizontalAlignment: Text.AlignHCenter
                                    text: root.lightTheme ? "Light\nTheme" : "Dark\nTheme"
                                    font.pixelSize: 11
                                    lineHeight: 1.05
                                    color: popupRoot.primaryText
                                }
                            }

                            MouseArea {
                                anchors.fill: parent
                                cursorShape: Qt.PointingHandCursor
                                onClicked: {
                                    root.lightTheme = !root.lightTheme
                                    root.runAction("toggle-theme")
                                }
                            }
                        }
                    }
                }
            }

            // Volume glass card
            Rectangle {
                Layout.fillWidth: true
                Layout.preferredHeight: 68
                radius: 16
                color: popupRoot.cardFill
                border.width: 1
                border.color: popupRoot.cardBorder

                ColumnLayout {
                    anchors.fill: parent
                    anchors.margins: 12
                    spacing: 6

                    RowLayout {
                        Layout.fillWidth: true
                        PlasmaComponents.Label {
                            text: "Volume"
                            font.bold: true
                            font.pixelSize: 13
                            color: popupRoot.primaryText
                            Layout.fillWidth: true
                        }
                        PlasmaComponents.Label {
                            text: root.volumeMuted ? "Muted" : (root.volumePct + "%")
                            font.pixelSize: 11
                            color: popupRoot.subText
                        }
                    }

                    RowLayout {
                        Layout.fillWidth: true
                        spacing: 10
                        Kirigami.Icon {
                            width: 18; height: 18
                            source: root.volumeMuted ? "audio-volume-muted" : (root.volumePct > 65 ? "audio-volume-high" : (root.volumePct > 25 ? "audio-volume-medium" : "audio-volume-low"))
                            color: popupRoot.primaryText
                            isMask: true
                            MouseArea {
                                anchors.fill: parent
                                cursorShape: Qt.PointingHandCursor
                                onClicked: root.runAction("toggle-mute")
                            }
                        }
                        PlasmaComponents.Slider {
                            id: volSlider
                            Layout.fillWidth: true
                            from: 0
                            to: 100
                            stepSize: 1
                            value: root.volumePct
                            onPressedChanged: root.draggingVolume = pressed
                            onMoved: {
                                root.volumePct = Math.round(value)
                                root.runAction("set-volume " + root.volumePct)
                            }
                        }
                    }
                }
            }

            // Display Brightness glass card
            Rectangle {
                Layout.fillWidth: true
                Layout.preferredHeight: 68
                radius: 16
                color: popupRoot.cardFill
                border.width: 1
                border.color: popupRoot.cardBorder

                ColumnLayout {
                    anchors.fill: parent
                    anchors.margins: 12
                    spacing: 6

                    RowLayout {
                        Layout.fillWidth: true
                        PlasmaComponents.Label {
                            text: "Display Brightness"
                            font.bold: true
                            font.pixelSize: 13
                            color: popupRoot.primaryText
                            Layout.fillWidth: true
                        }
                        PlasmaComponents.Label {
                            text: root.brightnessPct + "%"
                            font.pixelSize: 11
                            color: popupRoot.subText
                        }
                    }

                    RowLayout {
                        Layout.fillWidth: true
                        spacing: 10
                        Kirigami.Icon {
                            width: 18; height: 18
                            source: "brightness-high"
                            color: popupRoot.primaryText
                            isMask: true
                        }
                        PlasmaComponents.Slider {
                            id: brightSlider
                            Layout.fillWidth: true
                            from: 5
                            to: 100
                            stepSize: 1
                            value: root.brightnessPct
                            onPressedChanged: root.draggingBrightness = pressed
                            onMoved: {
                                root.brightnessPct = Math.round(value)
                                root.runAction("set-brightness " + root.brightnessPct)
                            }
                        }
                    }
                }
            }

            // Now Playing media glass card
            Rectangle {
                Layout.fillWidth: true
                Layout.fillHeight: true
                Layout.minimumHeight: 74
                radius: 16
                color: popupRoot.cardFill
                border.width: 1
                border.color: popupRoot.cardBorder

                RowLayout {
                    anchors.fill: parent
                    anchors.margins: 11
                    spacing: 10

                    Rectangle {
                        width: 48; height: 48; radius: 10
                        color: popupRoot.mutedCircle
                        clip: true
                        Image {
                            anchors.fill: parent
                            source: root.mediaArt
                            fillMode: Image.PreserveAspectCrop
                            visible: root.mediaArt.length > 0
                        }
                        Kirigami.Icon {
                            anchors.centerIn: parent
                            width: 24; height: 24
                            source: "elisa"
                            visible: root.mediaArt.length === 0
                        }
                    }

                    ColumnLayout {
                        Layout.fillWidth: true
                        spacing: 1
                        PlasmaComponents.Label {
                            text: root.mediaTitle
                            font.bold: true
                            font.pixelSize: 13
                            color: popupRoot.primaryText
                            elide: Text.ElideRight
                            Layout.fillWidth: true
                        }
                        PlasmaComponents.Label {
                            text: root.mediaArtist
                            font.pixelSize: 11
                            color: popupRoot.subText
                            elide: Text.ElideRight
                            Layout.fillWidth: true
                        }
                    }

                    RowLayout {
                        spacing: 6
                        Repeater {
                            model: [
                                { icon: "media-skip-backward", act: "media-prev" },
                                { icon: root.mediaPlaying ? "media-playback-paused" : "media-playback-playing", act: "media-playpause" },
                                { icon: "media-skip-forward", act: "media-next" }
                            ]
                            Rectangle {
                                width: 28; height: 28; radius: 14
                                color: btnArea.containsMouse ? Qt.rgba(1, 1, 1, 0.22) : "transparent"
                                border.width: 1.2
                                border.color: popupRoot.primaryText
                                Kirigami.Icon {
                                    anchors.centerIn: parent
                                    width: 14; height: 14
                                    source: modelData.icon
                                    color: popupRoot.primaryText
                                    isMask: true
                                }
                                MouseArea {
                                    id: btnArea
                                    anchors.fill: parent
                                    hoverEnabled: true
                                    cursorShape: Qt.PointingHandCursor
                                    onClicked: root.runAction(modelData.act)
                                }
                            }
                        }
                    }
                }
            }
        }
    }
}
