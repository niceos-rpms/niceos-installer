%global debug_package %{nil}

Summary:        Установщик операционной системы NiceOS / NiceOS operating system installer
Name:           niceos-installer
Packager:       ООО "НАЙС СОФТ ГРУПП" 5024245440 <niceos@ncsgp.ru>
Group:          System Environment/Base
Vendor:         NiceSOFT
Distribution:   NiceOS.Core
BugURL:         https://niceos.ru/package/%{name}
Release:        1%{?dist}
Version:       2.4
License:       ООО "НАЙС СОФТ ГРУПП" 5024245440
URL:           https://niceos.ru/
Source0:       %{name}-%{version}.tar.gz

BuildRequires: python3-devel
BuildRequires: python3-pyinstaller
BuildRequires: python3-requests
BuildRequires: python3-cracklib
BuildRequires: python3-passlib

Requires: python3-passlib
Requires: dosfstools
Requires: efibootmgr
Requires: glibc
Requires: gptfdisk
Requires: createrepo_c
Requires: grub2
Requires: grub2-theme
# Requires: docker

%ifarch x86_64
Requires: grub2-pc
%endif
#Requires:  multipath-tools

Requires: lvm2
Requires: zlib
Requires: cdrkit
Requires: findutils

Requires: python3-pyOpenSSL
Requires: python3-requests
Requires: python3-cracklib
#Requires: python3-curses
Requires: python3-PyYAML
Requires: python3-colorama

%description
----
niceos-installer - это утилита для установки операционной системы NiceOS. Она предоставляет удобный графический интерфейс для настройки и установки системы на ваш компьютер. С помощью niceos-installer вы можете легко выбрать язык, часовой пояс, разделы диска и другие параметры установки.
----

%prep
%autosetup -p1 -n niceos-installer-%{version}

%build
%py3_build

%install
%py3_install

%clean
rm -rf %{buildroot}

%files
%defattr(-,root,root)
%{python3_sitelib}/*
%{_bindir}/niceos-installer
%{_bindir}/niceos-iso-builder


%changelog
* Tue Apr 01 2025 Stanislav Belikov <sbelikov@ncsgp.ru> - 2.4-1
- Первая сборка для niceos-installer