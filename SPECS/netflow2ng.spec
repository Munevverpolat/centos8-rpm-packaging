%global debug_package %{nil}

Name:           netflow2ng
Version:        0.2.2
Release:        1%{?dist}
Summary:        NetFlow v9 and IPFIX proxy for ntopng

License:        MIT
URL:            https://github.com/synfinatic/netflow2ng
Source0:        https://github.com/synfinatic/%{name}/archive/refs/tags/v%{version}/%{name}-%{version}.tar.gz

BuildRequires:  zeromq-devel
BuildRequires:  pkgconf-pkg-config
BuildRequires:  systemd-rpm-macros

Requires:       zeromq
Requires:       systemd

%description
netflow2ng is a NetFlow v9 and IPFIX collector and proxy designed
to forward flow data to ntopng through ZeroMQ. It also provides
metrics and supports multiple output formats.

%prep
%autosetup

%build
mkdir -p dist

go build \
    -trimpath \
    -ldflags='-X "main.Version=%{version}" -X "main.Tag=v%{version}"' \
    -o dist/%{name} \
    ./cmd/...

%install
install -Dpm0755 dist/%{name} \
    %{buildroot}%{_bindir}/%{name}

install -Dpm0644 package/netflow2ng.service \
    %{buildroot}%{_unitdir}/netflow2ng.service

install -Dpm0644 package/netflow2ng.env \
    %{buildroot}%{_sysconfdir}/sysconfig/netflow2ng

%post
%systemd_post netflow2ng.service

%preun
%systemd_preun netflow2ng.service

%postun
%systemd_postun_with_restart netflow2ng.service

%files
%license LICENSE
%doc README.md
%{_bindir}/netflow2ng
%{_unitdir}/netflow2ng.service
%config(noreplace) %{_sysconfdir}/sysconfig/netflow2ng

%changelog
* Thu Jul 16 2026 Munevver Polat <munevver@example.com> - 0.2.2-1
- Initial RPM package for CentOS Stream 8
