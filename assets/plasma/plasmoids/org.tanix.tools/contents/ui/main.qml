import QtQuick
import QtQuick.Layouts
import org.kde.plasma.plasmoid
import org.kde.plasma.components as PlasmaComponents
import org.kde.kirigami as Kirigami
import org.kde.plasma.plasma5support as Plasma5Support

PlasmoidItem {
    id: root

    preferredRepresentation: compactRepresentation

    Plasma5Support.DataSource {
        id: execSource
        engine: "executable"
        connectedSources: []
        onNewData: function(sourceName, data) {
            disconnectSource(sourceName)
        }
        function run(cmd) {
            connectSource(cmd)
        }
    }

    compactRepresentation: Item {
        Layout.minimumWidth: lbl.implicitWidth + 14
        Layout.preferredWidth: Layout.minimumWidth
        Layout.fillHeight: true

        Rectangle {
            anchors.centerIn: parent
            width: parent.width
            height: Math.min(parent.height - 4, 20)
            radius: 5
            color: btnMouse.containsMouse || root.expanded
                ? Qt.rgba(1, 1, 1, 0.14)
                : "transparent"
        }

        PlasmaComponents.Label {
            id: lbl
            anchors.centerIn: parent
            text: "Actions"
            font.pixelSize: 13
            color: Kirigami.Theme.textColor
            verticalAlignment: Text.AlignVCenter
        }

        MouseArea {
            id: btnMouse
            anchors.fill: parent
            hoverEnabled: true
            cursorShape: Qt.PointingHandCursor
            onClicked: root.expanded = !root.expanded
        }
    }

    fullRepresentation: Item {
        Layout.minimumWidth: 204
        Layout.preferredWidth: 204
        Layout.minimumHeight: col.implicitHeight + 12
        Layout.preferredHeight: col.implicitHeight + 12

        ColumnLayout {
            id: col
            anchors {
                left: parent.left
                right: parent.right
                top: parent.top
                margins: 6
            }
            spacing: 2

            Repeater {
                model: [
                    { label: "Window Overview", icon: "view-grid", cmd: "kwin-overview" },
                    { label: "Show Desktop", icon: "user-desktop", cmd: "kwin-desktop" },
                    { label: "New Terminal", icon: "utilities-terminal", cmd: "open-terminal" },
                    { label: "Text Editor", icon: "accessories-text-editor", cmd: "open-editor" },
                    { label: "Take Screenshot", icon: "spectacle", cmd: "open-screenshot" },
                    { label: "System Monitor", icon: "utilities-system-monitor", cmd: "open-monitor" },
                    { label: "System Settings…", icon: "preferences-system", cmd: "open-settings" }
                ]

                Rectangle {
                    Layout.fillWidth: true
                    height: 28
                    radius: 6
                    color: rowMouse.containsMouse ? Qt.rgba(0.04, 0.52, 1.0, 0.85) : "transparent"

                    RowLayout {
                        anchors {
                            fill: parent
                            leftMargin: 9
                            rightMargin: 9
                        }
                        spacing: 8

                        Kirigami.Icon {
                            width: 16
                            height: 16
                            source: modelData.icon
                        }

                        PlasmaComponents.Label {
                            Layout.fillWidth: true
                            text: modelData.label
                            font.pixelSize: 13
                            color: rowMouse.containsMouse ? "#ffffff" : Kirigami.Theme.textColor
                            elide: Text.ElideRight
                        }
                    }

                    MouseArea {
                        id: rowMouse
                        anchors.fill: parent
                        hoverEnabled: true
                        cursorShape: Qt.PointingHandCursor
                        onClicked: {
                            execSource.run("tanix-cc-helper " + modelData.cmd)
                            root.expanded = false
                        }
                    }
                }
            }
        }
    }
}
