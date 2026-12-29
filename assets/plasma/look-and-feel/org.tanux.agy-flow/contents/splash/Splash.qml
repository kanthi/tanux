import QtQuick

Rectangle {
    id: root
    property int stage: 0
    color: "#0b1120"
    gradient: Gradient {
        GradientStop { position: 0; color: "#131c31" }
        GradientStop { position: 1; color: "#0b1120" }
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
            color: "#f1f5f9"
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
                    color: "#f1f5f9"
                    opacity: index < root.stage ? 1 : 0.2
                    Behavior on opacity { NumberAnimation { duration: 150 } }
                }
            }
        }
    }
}
