import QtQuick
import QtQuick.Layouts
import QtQuick.Controls as Controls
import org.kde.plasma.plasmoid
import org.kde.plasma.components as PC
import org.kde.kirigami as Kirigami
import org.kde.plasma.plasma5support as Support

PlasmoidItem {
    id: root
    preferredRepresentation: compactRepresentation
    readonly property var commands: [
        [i18n("Network…"), "systemsettings kcm_networkmanagement"],
        [i18n("Audio…"), "systemsettings kcm_pulseaudio"],
        [i18n("Displays…"), "systemsettings kcm_kscreen", true],
        [i18n("Appearance…"), "systemsettings kcm_lookandfeel"],
        [i18n("System Settings…"), "systemsettings", true]
    ]

    Support.DataSource {
        id: launcher
        engine: "executable"
        connectedSources: []
        onNewData: function(sourceName, data) { disconnectSource(sourceName) }
    }
    compactRepresentation: PC.ToolButton {
        Layout.preferredWidth: 34
        Layout.fillHeight: true
        contentItem: Item {
            Repeater {
                model: 2
                Rectangle {
                    anchors.centerIn: parent
                    anchors.verticalCenterOffset: index === 0 ? -4 : 4
                    width: 17
                    height: 2
                    radius: 1
                    color: Kirigami.Theme.textColor
                    Rectangle {
                        anchors.centerIn: parent
                        anchors.horizontalCenterOffset: index === 0 ? -4 : 4
                        width: 6
                        height: 6
                        radius: 3
                        color: Kirigami.Theme.textColor
                    }
                }
            }
        }
        Accessible.name: i18n("Quick Settings")
        checked: root.expanded
        onClicked: root.expanded = !root.expanded
    }
    fullRepresentation: FocusScope {
        Layout.minimumWidth: 248
        Layout.preferredWidth: 248
        Layout.minimumHeight: entries.implicitHeight + 12
        Layout.preferredHeight: Layout.minimumHeight
        Keys.onEscapePressed: root.expanded = false
        ColumnLayout {
            id: entries
            anchors.fill: parent
            anchors.margins: 6
            spacing: 0
            Repeater {
                model: root.commands
                delegate: ColumnLayout {
                    required property var modelData
                    Layout.fillWidth: true
                    spacing: 0
                    Rectangle {
                        visible: !!modelData[2]
                        Layout.fillWidth: true
                        Layout.margins: 5
                        implicitHeight: 1
                        color: Kirigami.Theme.textColor
                        opacity: 0.18
                    }
                    Controls.ItemDelegate {
                        Layout.fillWidth: true
                        implicitHeight: 29
                        text: modelData[0]
                        leftPadding: 12
                        highlighted: hovered || activeFocus
                        onClicked: {
                            root.expanded = false
                            launcher.connectSource(modelData[1])
                        }
                    }
                }
            }
        }
    }
}
