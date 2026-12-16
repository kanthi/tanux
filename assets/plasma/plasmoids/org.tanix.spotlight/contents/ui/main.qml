import QtQuick
import QtQuick.Layouts
import org.kde.plasma.plasmoid
import org.kde.kirigami as Kirigami
import org.kde.plasma.plasma5support as Plasma5Support

PlasmoidItem {
    id: root

    Layout.minimumWidth: 22
    Layout.preferredWidth: 22
    Layout.maximumWidth: 22
    Layout.fillHeight: true
    implicitWidth: 22
    implicitHeight: 22

    toolTipMainText: "Spotlight Search"
    toolTipSubText: "Search apps, files, and calculations (Alt+Space)"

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

    Rectangle {
        anchors.centerIn: parent
        width: 22
        height: Math.min(parent.height - 2, 20)
        radius: 5
        color: spotMouse.containsMouse
            ? Qt.rgba(1, 1, 1, 0.14)
            : "transparent"
    }

    // Crisp 13.5x13.5 pure-QML vector magnifying glass matching tray + CC scale
    Item {
        anchors.centerIn: parent
        width: 14
        height: 14

        Rectangle {
            x: 1.5
            y: 1.5
            width: 8.5
            height: 8.5
            radius: 4.25
            color: "transparent"
            border.width: 1.4
            border.color: Kirigami.Theme.textColor
            antialiasing: true
        }

        Rectangle {
            x: 8.8
            y: 9.6
            width: 4.2
            height: 1.4
            radius: 0.7
            color: Kirigami.Theme.textColor
            rotation: 45
            transformOrigin: Item.Left
            antialiasing: true
        }
    }

    MouseArea {
        id: spotMouse
        anchors.fill: parent
        hoverEnabled: true
        cursorShape: Qt.PointingHandCursor
        onClicked: execSource.run("tanix-cc-helper toggle-spotlight")
    }
}
