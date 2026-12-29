import QtQuick
import QtQuick.Controls as QQC2
import QtQuick.Layouts
import org.kde.kirigami as Kirigami

Kirigami.FormLayout {
    property alias cfg_showCpuRam: cpuRamBox.checked
    property alias cfg_showNetwork: netBox.checked
    property alias cfg_showGpu: gpuBox.checked

    QQC2.CheckBox {
        id: cpuRamBox
        Kirigami.FormData.label: i18n("Visible Cards:")
        text: i18n("System (CPU & RAM Rings)")
    }
    QQC2.CheckBox {
        id: netBox
        text: i18n("Network Throughput Bars")
    }
    QQC2.CheckBox {
        id: gpuBox
        text: i18n("GPU Load & Temperature")
    }
}
