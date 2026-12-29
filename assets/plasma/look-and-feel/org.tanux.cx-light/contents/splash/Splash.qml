import QtQuick

Rectangle {
    id: root
    property int stage: 0
    color: "#d4d8e0"
    gradient: Gradient {
        GradientStop { position: 0; color: "#f7f8fa" }
        GradientStop { position: 1; color: "#d4d8e0" }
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
            color: "#24272d"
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
                    color: "#24272d"
                    opacity: index < root.stage ? 1 : 0.2
                    Behavior on opacity { NumberAnimation { duration: 150 } }
                }
            }
        }
    }
}
