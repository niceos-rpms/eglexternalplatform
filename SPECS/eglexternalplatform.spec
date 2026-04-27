%global debug_package %{nil}
%bcond_with 32bit

Name:           eglexternalplatform
Version:        1.2.1
Release:        1%{?dist}
Summary:        EGL External Platform interface headers
Summary(ru):    Заголовочные файлы интерфейса EGL External Platform

License:        MIT
URL:            https://github.com/NVIDIA
Source0:        https://github.com/NVIDIA/eglexternalplatform/archive/%{version}/%{name}-%{version}.tar.gz

Packager:       NICE SOFT GROUP LLC (ООО "НАЙС СОФТ ГРУПП") 5024245440 <niceos@ncsgp.ru>
Vendor:         NiceSOFT
Distribution:   NiceOS.Core
BugURL:         https://bugs.niceos.ru/
VCS:            https://specs.niceos.ru/rmps/%{name}

BuildArch:      noarch

BuildRequires:  meson

%description
Header files for the EGL External Platform interface — a set of standard extensions enabling EGL to interoperate with external windowing/display platforms (e.g., X11/GLX, Wayland, GBM, Android, etc.). This package provides the .h files and metadata required to build projects that use EGL across multiple platform backends.

%description -l ru
Заголовочные файлы интерфейса EGL External Platform — стандартных расширений, позволяющих EGL взаимодействовать с внешними платформами окна/дисплея (например, X11/GLX, Wayland, GBM, Android и др.). Пакет предоставляет .h-файлы и метаданные, необходимые для сборки проектов, использующих EGL поверх различных платформенных бэкендов.

%if %{with 32bit}
%package_32bit
%endif

%prep
%autosetup

%build
%meson

%install
%meson_install

%if %{with 32bit}
install -d %{buildroot}/usr/lib32/pkgconfig
install -m 0644 %{buildroot}%{_datadir}/pkgconfig/eglexternalplatform.pc \
    %{buildroot}/usr/lib32/pkgconfig/eglexternalplatform.pc

sed -ri 's|^(libdir=).*|\1/usr/lib32|' %{buildroot}/usr/lib32/pkgconfig/eglexternalplatform.pc || :
%endif

%files
%license COPYING
%doc README.md samples
%{_includedir}/*
%{_datadir}/pkgconfig/eglexternalplatform.pc

%if %{with 32bit}
%files_32bit
%endif

%changelog
* Tue Jan 27 2026 NiceOS Team <niceos@ncsgp.ru> - 1.2.1-1
- Initial build for NiceOS (Первая сборка для НАЙС.ОС)
