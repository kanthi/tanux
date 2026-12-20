Name:           tanux-base
Version:        45.0
Release:        2%{?dist}
Summary:        Tanux shared base CLI tools, zsh, and zram defaults
License:        MIT
BuildArch:      noarch

Requires:       tanux-release
Requires:       git
Requires:       curl
Requires:       wget
Requires:       ripgrep
Requires:       fd-find
Requires:       bat
Requires:       fzf
Requires:       htop
Requires:       btop
Requires:       tmux
Requires:       neovim
Requires:       zsh
Requires:       jq
Requires:       unzip
Requires:       zram-generator-defaults
Requires:       dnf5-plugins

%description
Shared base layer installed on every Tanux Workstation and Server system:
everyday CLI tools, zsh defaults, and zram swap configuration.

%install
mkdir -p %{buildroot}%{_datadir}/tanux
mkdir -p %{buildroot}%{_sysconfdir}/systemd/zram-generator.conf.d

cat > %{buildroot}%{_datadir}/tanux/zshrc <<'EOF'
# Tanux default zsh configuration
HISTFILE=~/.zsh_history
HISTSIZE=10000
SAVEHIST=10000
setopt SHARE_HISTORY HIST_IGNORE_DUPS AUTO_CD

autoload -Uz compinit && compinit

if command -v starship >/dev/null 2>&1; then
  eval "$(starship init zsh)"
else
  PROMPT='%F{blue}%n@%m%f %F{magenta}%~%f %# '
fi
EOF

cat > %{buildroot}%{_sysconfdir}/systemd/zram-generator.conf.d/50-tanux.conf <<'EOF'
[zram0]
zram-size = min(ram / 2, 8192)
compression-algorithm = zstd
EOF

%posttrans
if [ -d %{_sysconfdir}/skel ]; then
  install -m 0644 %{_datadir}/tanux/zshrc %{_sysconfdir}/skel/.zshrc
fi

%files
%{_datadir}/tanux/zshrc
%config(noreplace) %{_sysconfdir}/systemd/zram-generator.conf.d/50-tanux.conf
