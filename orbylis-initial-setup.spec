# Hand maintained (scripts/gen-specs.py skips it, see EXPLICIT there): explicit %files, no catch-all globs.

Name:           orbylis-initial-setup
Version:        27.0
Release:        %autorelease -b 13
Summary:        Orbylis Desktop first-boot setup (systemd-homed accounts)
License:        GPL-3.0-or-later
URL:            https://github.com/orbylis/orbylis-initial-setup
# This spec lives in the source repository; the archive is "git archive" of the released commit
Source0:        %{name}-%{version}.tar.gz

# The account form needs a dictionary to accept a password, in its test too
BuildRequires:  cracklib-dicts
BuildRequires:  dbus-daemon
BuildRequires:  meson
BuildRequires:  gcc
BuildRequires:  vala
BuildRequires:  gettext
BuildRequires:  desktop-file-utils
BuildRequires:  libappstream-glib
BuildRequires:  iso-codes-devel
BuildRequires:  python3
BuildRequires:  pkgconfig(gee-0.8)
BuildRequires:  pkgconfig(gio-2.0)
BuildRequires:  pkgconfig(glib-2.0)
BuildRequires:  pkgconfig(gobject-2.0)
BuildRequires:  pkgconfig(granite-9)
BuildRequires:  pkgconfig(gtk4)
BuildRequires:  pkgconfig(gtk4-wayland)
BuildRequires:  pkgconfig(gtk4-x11)
BuildRequires:  pkgconfig(json-glib-1.0)
BuildRequires:  pkgconfig(libadwaita-1)
BuildRequires:  pkgconfig(pantheon-wayland-1)
BuildRequires:  pkgconfig(polkit-gobject-1)
BuildRequires:  pkgconfig(pwquality)
BuildRequires:  pkgconfig(systemd)
BuildRequires:  pkgconfig(x11)
BuildRequires:  pkgconfig(xkbregistry)

Requires:       systemd
Requires:       polkit
Requires:       python3
Requires:       cracklib-dicts
Requires:       dconf
Requires:       gnome-session
Requires:       gnome-settings-daemon
Requires:       orbylis-gala
Requires:       orbylis-pantheon-wayland

BuildRequires:  systemd-rpm-macros

%description
First-boot setup for Orbylis Desktop, which originated at elementary OS and is
now maintained by Orbylis. It creates the first user account with systemd-homed
through a small root helper started via pkexec.

%prep
%autosetup

%build
%meson
%meson_build

%check
%meson_test

%install
%meson_install
%find_lang org.orbylis.initial-setup

%post
%systemd_user_post org.orbylis.initial-setup.service org.orbylis.initial-setup.target

%preun
%systemd_user_preun org.orbylis.initial-setup.service org.orbylis.initial-setup.target

%postun
%systemd_user_postun org.orbylis.initial-setup.service org.orbylis.initial-setup.target

%files -f org.orbylis.initial-setup.lang
%license COPYING
%doc README.md
%{_bindir}/org.orbylis.initial-setup
%{_libexecdir}/orbylis-initial-setup-apply
%{_userunitdir}/gnome-session@orbylis-initial-setup.target.d/session.conf
%{_userunitdir}/org.orbylis.initial-setup.compositor@wayland.service
%{_userunitdir}/org.orbylis.initial-setup.service
%{_userunitdir}/org.orbylis.initial-setup.target
%{_datadir}/applications/org.orbylis.initial-setup.desktop
%{_datadir}/gnome-session/sessions/orbylis-initial-setup.session
%{_datadir}/icons/hicolor/16x16/apps/org.orbylis.initial-setup.svg
%{_datadir}/icons/hicolor/16x16@2/apps/org.orbylis.initial-setup.svg
%{_datadir}/icons/hicolor/24x24/apps/org.orbylis.initial-setup.svg
%{_datadir}/icons/hicolor/24x24@2/apps/org.orbylis.initial-setup.svg
%{_datadir}/icons/hicolor/32x32/apps/org.orbylis.initial-setup.svg
%{_datadir}/icons/hicolor/32x32@2/apps/org.orbylis.initial-setup.svg
%{_datadir}/icons/hicolor/48x48/apps/org.orbylis.initial-setup.svg
%{_datadir}/icons/hicolor/48x48@2/apps/org.orbylis.initial-setup.svg
%{_datadir}/icons/hicolor/64x64/apps/org.orbylis.initial-setup.svg
%{_datadir}/icons/hicolor/64x64@2/apps/org.orbylis.initial-setup.svg
%{_datadir}/icons/hicolor/128x128/apps/org.orbylis.initial-setup.svg
%{_datadir}/icons/hicolor/128x128@2/apps/org.orbylis.initial-setup.svg
%{_datadir}/metainfo/org.orbylis.initial-setup.metainfo.xml
%{_datadir}/polkit-1/actions/org.orbylis.initial-setup.policy
%{_datadir}/polkit-1/rules.d/org.orbylis.initial-setup.rules
%{_datadir}/wayland-sessions/orbylis-initial-setup.desktop

%changelog
%autochangelog
