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
    readonly property string session: "busctl --user call org.kde.LogoutPrompt /LogoutPrompt org.kde.LogoutPrompt "
    readonly property var commands: [
        [i18n("About Tanux"), "kinfocenter"],
        [i18n("Find Applications…"), "krunner", true],
        [i18n("System Settings…"), "systemsettings"],
        [i18n("Software Center…"), "plasma-discover"],
        [i18n("Recent Documents"), "dolphin recentdocuments:/", true],
        [i18n("System Monitor…"), "plasma-systemmonitor"],
        [i18n("Sleep"), "systemctl suspend", true],
        [i18n("Restart…"), session + "promptReboot"],
        [i18n("Shut Down…"), session + "promptShutDown"],
        [i18n("Lock Screen"), "loginctl lock-session", true],
        [i18n("Log Out…"), session + "promptLogout"]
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
        icon.name: "tanux-logo"
        icon.width: 21
        icon.height: 21
        Accessible.name: i18n("Tanux System Menu")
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
