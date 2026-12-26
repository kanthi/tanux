Name:           tanux-release
Version:        45.0
Release:        2%{?dist}
Summary:        Tanux Linux release metadata and identity
License:        MIT
BuildArch:      noarch

%description
Tanux Linux release metadata, MOTD, and system identity defaults built on Fedora 45.

%install
mkdir -p %{buildroot}%{_sysconfdir}/profile.d
mkdir -p %{buildroot}%{_datadir}/tanux

cat > %{buildroot}%{_datadir}/tanux/release <<'EOF'
NAME="Tanux"
PRETTY_NAME="Tanux 45"
ID=tanux
ID_LIKE=fedora
VERSION="45"
VERSION_ID=45
VARIANT="Desktop"
VARIANT_ID=desktop
HOME_URL="https://github.com/kanthi/tanux"
ANSI_COLOR="0;36"
CPE_NAME="cpe:/o:tanux:tanux:45"
DEFAULT_HOSTNAME="tanux"
LOGO=tanux-logo
EOF

cat > %{buildroot}%{_sysconfdir}/profile.d/tanux-motd.sh <<'EOF'
# Tanux shell environment defaults
export TANUX_VERSION="45"
EOF

%files
%{_datadir}/tanux/release
%{_sysconfdir}/profile.d/tanux-motd.sh
