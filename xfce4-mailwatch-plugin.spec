Summary:	Mail Watcher plugin for the Xfce panel
Name:		xfce4-mailwatch-plugin
Version:	1.4.0
Release:	2
License:	GPLv2+
Group:		Graphical desktop/Xfce
URL:		https://docs.xfce.org/panel-plugins/xfce4-mailwatch-plugin/start
Source0:	https://archive.xfce.org/src/panel-plugins/xfce4-mailwatch-plugin/1.4/xfce4-mailwatch-plugin-%{version}.tar.bz2
BuildRequires:	meson
BuildRequires:	make
BuildRequires:	pkgconfig(libxfce4panel-2.0)
BuildRequires:	pkgconfig(libxfce4ui-2)
BuildRequires:	pkgconfig(exo-2)
BuildRequires:	gnutls-devel
BuildRequires:	pkgconfig(libgcrypt)

BuildRequires:	xfce4-dev-tools
Requires:	xfce4-panel

%description
Mailwatch is a mail watcher plugin for the Xfce 4 panel.

%prep
%autosetup -p1

%build
%define Werror_cflags %nil

%meson
%meson_build

%install
%meson_install

%find_lang %{name}

%files -f %{name}.lang
%doc AUTHORS README*
%{_libdir}/xfce4/panel/plugins/libmailwatch.so
%{_datadir}/xfce4/panel/plugins/mailwatch.desktop
%{_iconsdir}/hicolor/*/apps/*.png
%{_iconsdir}/hicolor/scalable/apps/*.svg
