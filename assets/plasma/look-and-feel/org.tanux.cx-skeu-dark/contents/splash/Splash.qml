/*
 * CX-Skeu Dark (org.tanux.cx-skeu-dark) KDE Plasma 6.8 Startup Splash Screen
 * Displays Tanux Aperture branding and smooth stage-driven progress instead of KDE gear logo.
 */
import QtQuick
import org.kde.kirigami as Kirigami

Rectangle {
    id: root
    color: "#000000"

    property int stage

    onStageChanged: {
        if (stage === 1) {
            introAnimation.running = true;
        } else if (stage === 2) {
            introAnimation.running = true;
        } else if (stage === 5) {
            loaderFadeOut.running = true;
        }
    }

    Item {
        id: content
        anchors.fill: parent
        opacity: 0


        Column {
            id: centerBlock
            anchors.centerIn: parent
            spacing: Kirigami.Units.gridUnit * 1.4

            Image {
                id: tanuxLogo
                anchors.horizontalCenter: parent.horizontalCenter
                source: "images/tanux-logo.svg"
                sourceSize.width: Kirigami.Units.gridUnit * 7
                sourceSize.height: Kirigami.Units.gridUnit * 7
                width: Kirigami.Units.gridUnit * 7
                height: Kirigami.Units.gridUnit * 7
                smooth: true
                mipmap: true
            }

            Item {
                id: loaderGroup
                anchors.horizontalCenter: parent.horizontalCenter
                width: 220
                height: Kirigami.Units.gridUnit * 3.5

                Image {
                    id: busySpinner
                    anchors.top: parent.top
                    anchors.horizontalCenter: parent.horizontalCenter
                    source: "images/spinner.svg"
                    sourceSize.width: Kirigami.Units.gridUnit * 2
                    sourceSize.height: Kirigami.Units.gridUnit * 2
                    width: Kirigami.Units.gridUnit * 2
                    height: Kirigami.Units.gridUnit * 2
                    smooth: true

                    RotationAnimator on rotation {
                        from: 0
                        to: 360
                        duration: 1200
                        loops: Animation.Infinite
                        running: Kirigami.Units.longDuration > 1
                    }
                }

                Rectangle {
                    id: progressTrack
                    anchors.top: busySpinner.bottom
                    anchors.topMargin: Kirigami.Units.gridUnit * 0.9
                    anchors.horizontalCenter: parent.horizontalCenter
                    width: 200
                    height: 3
                    radius: 1.5
                    color: "#3a3a3c"

                    Rectangle {
                        id: progressFill
                        anchors.left: parent.left
                        anchors.top: parent.top
                        anchors.bottom: parent.bottom
                        radius: 1.5
                        color: "#f5f5f7"
                        width: Math.max(16, Math.round(parent.width * Math.min(1.0, Math.max(0.14, root.stage / 6.0))))

                        Behavior on width {
                            NumberAnimation {
                                duration: Kirigami.Units.longDuration
                                easing.type: Easing.OutCubic
                            }
                        }
                    }
                }
            }
        }

        // Bottom-center subtle Tanux watermark lockup (consistent with Plymouth boot splash)
        Image {
            id: bottomWatermark
            anchors.horizontalCenter: parent.horizontalCenter
            anchors.bottom: parent.bottom
            anchors.bottomMargin: Kirigami.Units.gridUnit * 2
            source: "images/tanux-watermark.svg"
            sourceSize.width: 149
            sourceSize.height: 43
            width: 149
            height: 43
            opacity: 0.72
            smooth: true
        }
    }

    ParallelAnimation {
        id: introAnimation
        running: true

        NumberAnimation {
            target: content
            property: "opacity"
            to: 1
            duration: Kirigami.Units.veryLongDuration
            easing.type: Easing.InOutQuad
        }

    }

    NumberAnimation {
        id: loaderFadeOut
        target: loaderGroup
        property: "opacity"
        to: 0
        duration: Kirigami.Units.longDuration
        easing.type: Easing.InOutQuad
    }
}
