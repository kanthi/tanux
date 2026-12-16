Name:           tanux-security
Version:        45.0
Release:        1%{?dist}
Summary:        Tanux Security Edition (hardened KDE + curated security toolkit)
License:        MIT
BuildArch:      noarch

Requires:       tanux-desktop-kde
Requires:       nmap
Requires:       wireshark
Requires:       tcpdump
Requires:       john
Requires:       hashcat
Requires:       hydra
Requires:       sqlmap
Requires:       aircrack-ng
Requires:       binwalk
Requires:       gdb
Requires:       strace
Requires:       ltrace
Requires:       tor
Requires:       openvpn
Requires:       wireguard-tools

%description
Tanux Security Edition: minimal hardened KDE Plasma desktop paired with a
curated Fedora security and network analysis toolset.

%install
mkdir -p %{buildroot}%{_datadir}/tanux
echo "security" > %{buildroot}%{_datadir}/tanux/edition

%files
%{_datadir}/tanux/edition
