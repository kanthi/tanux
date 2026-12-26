import QtQuick

Rectangle {
    id: root
    property int stage: 0
    color: "@BACKGROUND@"
    gradient: Gradient {
        GradientStop { position: 0; color: "@TOP@" }
        GradientStop { position: 1; color: "@BACKGROUND@" }
    }
    Column {
        anchors.centerIn: parent
        spacing: 22
        Image {
            anchors.horizontalCenter: parent.horizontalCenter
            source: "images/grid.svg"
            width: Math.min(112, root.height / 6)
            height: width
            sourceSize: Qt.size(width * 2, height * 2)
        }
        Text {
            anchors.horizontalCenter: parent.horizontalCenter
            text: "Tanux"
            color: "@INK@"
            font.pixelSize: 30
            font.weight: Font.DemiBold
            font.letterSpacing: 0.6
        }
        Row {
            anchors.horizontalCenter: parent.horizontalCenter
            spacing: 7
            Repeater {
                model: 6
                Rectangle {
                    required property int index
                    width: 7
                    height: 7
                    radius: 3.5
                    color: "@INK@"
                    opacity: index < root.stage ? 1 : 0.2
                    Behavior on opacity { NumberAnimation { duration: 150 } }
                }
            }
        }
    }
}
