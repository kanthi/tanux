import QtQuick
import QtQuick.Layouts
import org.kde.plasma.plasmoid
import org.kde.plasma.components as PlasmaComponents
import org.kde.kirigami as Kirigami
import org.kde.taskmanager as TaskManager
import org.kde.plasma.plasma5support as Plasma5Support

PlasmoidItem {
    id: root

    property string appName: "Tanux"
    property bool hasActiveWindow: false
    property var activeModelIndex: null

    preferredRepresentation: compactRepresentation

    TaskManager.TasksModel {
        id: tasksModel
        filterByVirtualDesktop: true
        filterByActivity: true
        onActiveTaskChanged: root.syncActiveApp()
        onDataChanged: root.syncActiveApp()
        onRowsInserted: root.syncActiveApp()
        onRowsRemoved: root.syncActiveApp()
        onModelReset: root.syncActiveApp()
    }

    function cleanAppTitle(rawApp, rawDisplay) {
        var name = (rawApp || "").trim()
        if (name.length === 0 && rawDisplay) {
            var parts = String(rawDisplay).split(" — ")
            name = parts[parts.length - 1].trim()
        }
        var lower = name.toLowerCase()
        if (lower === "calamares" || name === "Tanux Installer" || name === "Tanix Installer") {
            return "Tanux Installer"
        }
        if (lower === "plasma" || lower === "plasmashell" || name.length === 0) {
            return "Tanux"
        }
        return name.charAt(0).toUpperCase() + name.slice(1)
    }

    function syncActiveApp() {
        var idx = tasksModel.activeTask
        if (idx && idx.valid) {
            var isWin = tasksModel.data(idx, TaskManager.AbstractTasksModel.IsWindow)
            var isMin = tasksModel.data(idx, TaskManager.AbstractTasksModel.IsMinimized)
            if (isWin && !isMin) {
                var rawApp = tasksModel.data(idx, TaskManager.AbstractTasksModel.AppName)
                var rawDisp = tasksModel.data(idx, Qt.DisplayRole)
                var resolved = cleanAppTitle(rawApp, rawDisp)
                root.appName = resolved
                root.hasActiveWindow = (resolved !== "Tanux")
                root.activeModelIndex = idx
                return
            }
        }
        root.appName = "Tanux"
        root.hasActiveWindow = false
        root.activeModelIndex = null
    }

    Component.onCompleted: syncActiveApp()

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
        Layout.minimumWidth: labelItem.implicitWidth + 14
        Layout.preferredWidth: Layout.minimumWidth
        Layout.maximumWidth: Math.min(200, Layout.minimumWidth)
        Layout.fillHeight: true

        Rectangle {
            anchors.centerIn: parent
            width: parent.width
            height: Math.min(parent.height - 4, 22)
            radius: 5
            color: mouseArea.containsMouse || root.expanded
                ? Qt.rgba(1, 1, 1, 0.14)
                : "transparent"
        }

        PlasmaComponents.Label {
            id: labelItem
            anchors.centerIn: parent
            width: Math.min(implicitWidth, 186)
            text: root.appName
            font.bold: true
            font.pixelSize: 13
            color: Kirigami.Theme.textColor
            elide: Text.ElideRight
            horizontalAlignment: Text.AlignHCenter
            verticalAlignment: Text.AlignVCenter
        }

        MouseArea {
            id: mouseArea
            anchors.fill: parent
            hoverEnabled: true
            cursorShape: Qt.PointingHandCursor
            onClicked: root.expanded = !root.expanded
        }
    }

    fullRepresentation: Item {
        Layout.minimumWidth: 204
        Layout.preferredWidth: 204
        Layout.minimumHeight: menuCol.implicitHeight + 12
        Layout.preferredHeight: menuCol.implicitHeight + 12

        ColumnLayout {
            id: menuCol
            anchors {
                left: parent.left
                right: parent.right
                top: parent.top
                margins: 6
            }
            spacing: 2

            PlasmaComponents.Label {
                Layout.fillWidth: true
                Layout.leftMargin: 10
                Layout.topMargin: 4
                Layout.bottomMargin: 4
                text: root.hasActiveWindow ? root.appName : "Tanux Desktop"
                font.bold: true
                font.pixelSize: 12
                opacity: 0.65
                elide: Text.ElideRight
            }

            Rectangle {
                Layout.fillWidth: true
                height: 1
                color: Qt.rgba(1, 1, 1, 0.12)
            }

            Repeater {
                model: root.hasActiveWindow ? [
                    { label: "Minimize", act: "minimize" },
                    { label: "Maximize / Restore", act: "maximize" },
                    { label: "Keep Above Others", act: "above" },
                    { label: "Close " + root.appName, act: "close" }
                ] : [
                    { label: "About This System", act: "about" },
                    { label: "System Settings…", act: "settings" },
                    { label: "Display & Resolution…", act: "display" },
                    { label: "Window Overview", act: "overview" }
                ]

                Rectangle {
                    Layout.fillWidth: true
                    height: 28
                    radius: 6
                    color: itemMouse.containsMouse ? Kirigami.Theme.highlightColor : "transparent"

                    PlasmaComponents.Label {
                        anchors {
                            left: parent.left
                            right: parent.right
                            verticalCenter: parent.verticalCenter
                            leftMargin: 10
                            rightMargin: 10
                        }
                        text: modelData.label
                        font.pixelSize: 13
                        color: itemMouse.containsMouse ? "#ffffff" : Kirigami.Theme.textColor
                        elide: Text.ElideRight
                    }

                    MouseArea {
                        id: itemMouse
                        anchors.fill: parent
                        hoverEnabled: true
                        cursorShape: Qt.PointingHandCursor
                        onClicked: {
                            var idx = root.activeModelIndex
                            if (modelData.act === "minimize" && idx) {
                                tasksModel.requestToggleMinimized(idx)
                            } else if (modelData.act === "maximize" && idx) {
                                tasksModel.requestToggleMaximized(idx)
                            } else if (modelData.act === "above" && idx) {
                                tasksModel.requestToggleKeepAbove(idx)
                            } else if (modelData.act === "close" && idx) {
                                tasksModel.requestClose(idx)
                            } else if (modelData.act === "about") {
                                execSource.run("kinfocenter")
                            } else if (modelData.act === "settings") {
                                execSource.run("systemsettings")
                            } else if (modelData.act === "display") {
                                execSource.run("systemsettings kcm_kscreen")
                            } else if (modelData.act === "overview") {
                                execSource.run("busctl --user call org.kde.kglobalaccel /component/kwin org.kde.kglobalaccel.Component invokeShortcut s Overview")
                            }
                            root.expanded = false
                        }
                    }
                }
            }
        }
    }
}
