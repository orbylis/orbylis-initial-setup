# Orbylis Initial Setup

First-boot setup for [Orbylis Desktop](https://orbylis.org/), which originated as
[elementary/initial-setup](https://github.com/elementary/initial-setup), has been heavily modified and is now maintained by Orbylis. Pages: language, keyboard layout,
network, device name and user account. Accounts are created with **systemd-homed** (`homectl create`, encrypted LUKS home;
an unencrypted subvolume/directory only after the user confirms) by the root helper `orbylis-initial-setup-apply`, started through pkexec
(polkit action `org.orbylis.initial-setup.apply`); it also writes the locale and keyboard defaults and the
`/var/lib/orbylis/initial-setup.done` stamp.

The default apps are not part of the OS image: `os-image`'s `orbylis-flatpak-preinstall` service downloads them from first
boot. If it is still running when setup is finished, a progress page waits for it (`/run/orbylis-preinstall/status.json`);
when the download fails or stalls, the user can finish anyway.

The setup session (`session/`) is a gnome-session + gala (`GALA_SESSION_TYPE=installer`) session meant to be run
by greetd as the `orbylis-setup` system user while the stamp does not exist yet (see `orbylis/os-image`).

Changes are kept downstream; elementary does not accept AI-assisted patches.

    meson setup build --prefix=/usr && ninja -C build test
