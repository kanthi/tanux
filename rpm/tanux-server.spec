Name:           tanux-server
Version:        45.0
Release:        1%{?dist}
Summary:        Tanux Server base hardening and role metapackages
License:        MIT
BuildArch:      noarch

Requires:       tanux-base
Requires:       fail2ban
Requires:       dnf5-plugin-automatic
Requires:       openssh-server
Requires:       firewalld

%description
Hardened Tanux Server base: fail2ban, automatic nightly security updates,
firewalld, and SSH key-only authentication defaults.

%package web
Summary:        Tanux Server Web role (Caddy)
Requires:       %{name} = %{version}-%{release}
Requires:       caddy
%description web
Tanux Server Web role with Caddy web server.

%package ftp
Summary:        Tanux Server FTP role (vsftpd)
Requires:       %{name} = %{version}-%{release}
Requires:       vsftpd
%description ftp
Tanux Server FTP role with vsftpd.

%package containers
Summary:        Tanux Server Containers role (Podman)
Requires:       %{name} = %{version}-%{release}
Requires:       podman
Requires:       podman-compose
Requires:       buildah
Requires:       skopeo
%description containers
Tanux Server Containers role with rootless Podman, Buildah, and Skopeo.

%package db
Summary:        Tanux Server Database role (PostgreSQL)
Requires:       %{name} = %{version}-%{release}
Requires:       postgresql-server
Requires:       postgresql-contrib
%description db
Tanux Server Database role with PostgreSQL.

%install
mkdir -p %{buildroot}%{_sysconfdir}/ssh/sshd_config.d
cat > %{buildroot}%{_sysconfdir}/ssh/sshd_config.d/50-tanux-hardening.conf <<'EOF'
PasswordAuthentication no
PermitRootLogin no
KbdInteractiveAuthentication no
EOF

%files
%config(noreplace) %{_sysconfdir}/ssh/sshd_config.d/50-tanux-hardening.conf

%files web
%files ftp
%files containers
%files db
