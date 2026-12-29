import QtQuick
import QtQuick.Layouts
import org.kde.plasma.plasmoid
import org.kde.plasma.core as PlasmaCore
import org.kde.kirigami as Kirigami
import org.kde.ksysguard.sensors as Sensors

PlasmoidItem {
    id: root
    Plasmoid.backgroundHints: PlasmaCore.Types.NoBackground

    Layout.preferredWidth: 244
    Layout.preferredHeight: mainCol.implicitHeight
    implicitWidth: 244
    implicitHeight: mainCol.implicitHeight

    property bool showCpuRam: Plasmoid.configuration.showCpuRam
    property bool showNetwork: Plasmoid.configuration.showNetwork
    property bool showGpu: Plasmoid.configuration.showGpu

    property real cpuPct: Math.max(0, Math.min(100, Number(cpuSensor.value) || 0))
    property real ramPct: Math.max(0, Math.min(100, Number(ramPctSensor.value) || 0))
    property real ramUsedGb: (Number(ramUsedSensor.value) || 0) / (1024 * 1024 * 1024)
    property real netDownMb: (Number(netDownSensor.value) || 0) / (1024 * 1024)
    property real netUpMb: (Number(netUpSensor.value) || 0) / (1024 * 1024)
    property real gpuPct: Math.max(0, Math.min(100, Number(gpuLoadSensor.value) || 0))
    property real gpuTemp: Number(gpuTempSensor.value) || 0
    property var netHistory: [0.25, 0.45, 0.35, 0.72, 0.58, 0.32]

    Sensors.Sensor { id: cpuSensor; sensorId: "cpu/all/usage"; updateRateLimit: 1500 }
    Sensors.Sensor { id: ramPctSensor; sensorId: "memory/physical/usedPercent"; updateRateLimit: 2000 }
    Sensors.Sensor { id: ramUsedSensor; sensorId: "memory/physical/used"; updateRateLimit: 2000 }
    Sensors.Sensor { id: netDownSensor; sensorId: "network/all/download"; updateRateLimit: 1500 }
    Sensors.Sensor { id: netUpSensor; sensorId: "network/all/upload"; updateRateLimit: 1500 }
    Sensors.Sensor { id: gpuLoadSensor; sensorId: "gpu/all/usage"; updateRateLimit: 2000 }
    Sensors.Sensor { id: gpuTempSensor; sensorId: "gpu/gpu0/temperature"; updateRateLimit: 3000 }

    Timer {
        interval: 1500
        running: root.showNetwork
        repeat: true
        onTriggered: {
            var level = Math.max(0.15, Math.min(1.0, (root.netDownMb + root.netUpMb) / 10.0))
            var arr = root.netHistory.slice(1)
            arr.push(level)
            root.netHistory = arr
        }
    }

    component GlassCard: Rectangle {
        radius: 18
        color: Qt.rgba(0.08, 0.12, 0.20, 0.52)
        border.width: 1
        border.color: Qt.rgba(1, 1, 1, 0.24)
    }

    component RingGauge: Canvas {
        property real value: 0
        property color ringColor: "#38bdf8"
        width: 40; height: 40
        onValueChanged: requestPaint()
        onPaint: {
            var ctx = getContext("2d")
            ctx.reset()
            var cx = width / 2, cy = height / 2, r = width / 2 - 4
            ctx.lineWidth = 3.8
            ctx.lineCap = "round"
            ctx.strokeStyle = "rgba(255,255,255,0.14)"
            ctx.beginPath()
            ctx.arc(cx, cy, r, 0, Math.PI * 2)
            ctx.stroke()
            ctx.strokeStyle = ringColor
            ctx.beginPath()
            ctx.arc(cx, cy, r, -Math.PI / 2, -Math.PI / 2 + (Math.PI * 2 * Math.max(0, Math.min(100, value)) / 100))
            ctx.stroke()
        }
    }

    ColumnLayout {
        id: mainCol
        anchors.left: parent.left
        anchors.right: parent.right
        spacing: 10

        // 2x1 System Card: CPU & RAM Circular Rings
        GlassCard {
            visible: root.showCpuRam
            Layout.fillWidth: true
            implicitHeight: 92

            ColumnLayout {
                anchors.fill: parent
                anchors.margins: 12
                spacing: 8

                RowLayout {
                    Layout.fillWidth: true
                    Text {
                        text: "SYSTEM"
                        font.pixelSize: 10
                        font.weight: Font.DemiBold
                        color: "#94a3b8"
                    }
                    Item { Layout.fillWidth: true }
                    Text {
                        text: root.cpuPct > 85 ? "High Load" : "Nominal"
                        font.pixelSize: 10
                        font.family: "monospace"
                        color: root.cpuPct > 85 ? "#fbbf24" : "#34d399"
                    }
                }

                RowLayout {
                    Layout.fillWidth: true
                    spacing: 12

                    RowLayout {
                        Layout.fillWidth: true
                        spacing: 8
                        RingGauge { value: root.cpuPct; ringColor: "#34d399" }
                        ColumnLayout {
                            spacing: 0
                            Text { text: Math.round(root.cpuPct) + "%"; font.pixelSize: 13; font.bold: true; font.family: "monospace"; color: "#f8fafc" }
                            Text { text: "CPU"; font.pixelSize: 10; color: "#94a3b8" }
                        }
                    }

                    RowLayout {
                        Layout.fillWidth: true
                        spacing: 8
                        RingGauge { value: root.ramPct; ringColor: "#38bdf8" }
                        ColumnLayout {
                            spacing: 0
                            Text { text: root.ramUsedGb.toFixed(1) + "G"; font.pixelSize: 13; font.bold: true; font.family: "monospace"; color: "#f8fafc" }
                            Text { text: "RAM"; font.pixelSize: 10; color: "#94a3b8" }
                        }
                    }
                }
            }
        }

        // Bottom 1x1 + 1x1 Row: Network Bars + GPU Ring
        RowLayout {
            visible: root.showNetwork || root.showGpu
            Layout.fillWidth: true
            spacing: 10

            GlassCard {
                visible: root.showNetwork
                Layout.fillWidth: true
                implicitHeight: 92

                ColumnLayout {
                    anchors.fill: parent
                    anchors.margins: 11
                    spacing: 6

                    RowLayout {
                        Layout.fillWidth: true
                        Text { text: "NET"; font.pixelSize: 10; font.weight: Font.DemiBold; color: "#94a3b8" }
                        Item { Layout.fillWidth: true }
                        Rectangle { width: 6; height: 6; radius: 3; color: "#38bdf8" }
                    }

                    RowLayout {
                        Layout.fillWidth: true
                        Layout.preferredHeight: 26
                        spacing: 3
                        Repeater {
                            model: root.netHistory
                            Rectangle {
                                Layout.fillWidth: true
                                Layout.alignment: Qt.AlignBottom
                                Layout.preferredHeight: Math.max(5, 24 * modelData)
                                radius: 2
                                color: index === 5 ? "#a78bfa" : "#38bdf8"
                                opacity: 0.55 + 0.45 * modelData
                            }
                        }
                    }

                    RowLayout {
                        Layout.fillWidth: true
                        Text { text: "↓" + root.netDownMb.toFixed(1) + "M"; font.pixelSize: 9.5; font.family: "monospace"; color: "#38bdf8" }
                        Item { Layout.fillWidth: true }
                        Text { text: "↑" + root.netUpMb.toFixed(1) + "M"; font.pixelSize: 9.5; font.family: "monospace"; color: "#a78bfa" }
                    }
                }
            }

            GlassCard {
                visible: root.showGpu
                Layout.fillWidth: true
                implicitHeight: 92

                ColumnLayout {
                    anchors.fill: parent
                    anchors.margins: 11
                    spacing: 6

                    RowLayout {
                        Layout.fillWidth: true
                        Text { text: "GPU"; font.pixelSize: 10; font.weight: Font.DemiBold; color: "#94a3b8" }
                        Item { Layout.fillWidth: true }
                        Text {
                            text: root.gpuTemp > 0 ? Math.round(root.gpuTemp) + "°C" : "Vulkan"
                            font.pixelSize: 9.5
                            font.family: "monospace"
                            color: "#94a3b8"
                        }
                    }

                    RowLayout {
                        Layout.fillWidth: true
                        spacing: 7
                        RingGauge { width: 36; height: 36; value: root.gpuPct; ringColor: "#a78bfa" }
                        ColumnLayout {
                            spacing: 0
                            Text { text: Math.round(root.gpuPct) + "%"; font.pixelSize: 12.5; font.bold: true; font.family: "monospace"; color: "#f8fafc" }
                            Text { text: "Load"; font.pixelSize: 9.5; color: "#94a3b8" }
                        }
                    }
                }
            }
        }
    }
}
