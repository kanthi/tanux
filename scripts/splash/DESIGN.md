# CX Splash icon design

The dock uses the reference's front-facing objects and soft square silhouettes. The nine raised keys identify the launcher. The same order and spacing apply in all four variants. Small symbols use the KDE text color and a second opacity level. File types have a folded corner so a document stays distinct from the application that opens it.

The [KDE icon guidelines](https://develop.kde.org/hig/icons/) informed the emphasis on recognizable actions. The [freedesktop naming specification](https://specifications.freedesktop.org/icon-naming/) informs generic names and contexts. Tanux aliases preserve compatibility with the CX Simple index. Multiple desktop IDs can resolve to a single design.

## What the artwork communicates

| Application or role | Visual decision |
| --- | --- |
| [Dolphin](https://apps.kde.org/dolphin/) | The two signposts point to different destinations. Folder tabs and white badges identify the places inside Dolphin. |
| [Elisa](https://apps.kde.org/elisa/) | A reflective disc and pink pickup mean music playback. [ISO Image Writer](https://apps.kde.org/isoimagewriter/) adds a USB stick and a write arrow. |
| [Merkuro](https://apps.kde.org/merkuro/) and [KClock](https://apps.kde.org/kclock/) | Rings and one selected date distinguish the calendar from the circular dial and minute marks. |
| [Gwenview](https://apps.kde.org/gwenview/), [Koko](https://apps.kde.org/koko/) and [Spectacle](https://apps.kde.org/spectacle/) | The gallery flower identifies the viewer. Stacked prints represent a collection. Viewfinder corners and a recording dot mean screen capture. |
| [Marknote](https://apps.kde.org/marknote/) and [Kate](https://apps.kde.org/kate/) | Ruled paper and a pencil identify notes. Code brackets, a slash and a cursor identify the editor. |
| [NeoChat](https://apps.kde.org/neochat/) and [KDE Connect](https://apps.kde.org/kdeconnect/) | A smiling bubble means conversation. A phone behind a bubble denotes SMS, while paired screens represent device integration. |
| [Konsole](https://apps.kde.org/konsole/) and [System Monitor](https://apps.kde.org/plasma-systemmonitor/) | A prompt and a pulse trace share a recessed screen. Their contours stay distinct in grayscale. |
| Mail and browser | A scalloped stamp with a postmark identifies mail. A globe and folded plane identify browsing. [Konqueror](https://apps.kde.org/konqueror/) has a compass. |
| [Discover](https://apps.kde.org/discover/) and [Ark](https://apps.kde.org/ark/) | A download arrow lands on a parcel. Interlocking teeth and a pull tab identify a compressed archive. |
| System Settings and [Filelight](https://apps.kde.org/filelight/) | The wrench fits around a hex nut. Concentric segments depict nested disk usage. |
| [Kdenlive](https://apps.kde.org/kdenlive/), [Audacity](https://www.audacityteam.org/) and [OBS](https://obsproject.com/) | A playhead over tracks, headphones around a waveform and a three-part aperture distinguish editing and recording tools. |
| [LibreOffice](https://www.libreoffice.org/discover/libreoffice/) | One folded sheet links the suite. Lines, cells, a slide, a cylinder, shapes, a sum and a grid distinguish its components. |
| [KColorChooser](https://apps.kde.org/kcolorchooser/) and [Skanpage](https://apps.kde.org/skanpage/) | A pivoting swatch fan identifies color selection. A light bar across a sheet identifies scanning. |

## Materials and sizes

The rendering grid is 100 units wide. The outer shell starts at 3 units. A broad top reflection, narrow bevel and short layered shadows give each object depth without bitmap content or filter dependencies. The monochrome variants use separate neutral ramps for metal, paper, glass and painted surfaces. Dark tiles use light marks for the selected date, checklist and download. The battery bolt sits beside the meter so the charging state never covers the fill.

Edit the vector sources here and run the [build and packaging commands](../../README.md#cx-splash). Inspect panel marks at 16 and 22 pixels, then check the app art at 24, 48 and 96 pixels. The archive checker compares icon coverage across all variants, resolves aliases and checks neutral colors. The dock test runs the layout in simulated Plasma profiles.
