Name:           msmtp
Version:        1.8.25
Release:        1%{?dist}
Summary:        SMTP client with support for multiple accounts

License:        GPL-3.0-or-later
URL:            https://marlam.de/msmtp/
Source0:        https://marlam.de/msmtp/releases/%{name}-%{version}.tar.xz
BuildRequires:  gcc
BuildRequires:  make
BuildRequires:  gnutls-devel
BuildRequires:  gettext
BuildRequires:  pkgconf-pkg-config

%description
msmtp is an SMTP client that can be used to send mail through
one or more configured SMTP servers. It supports TLS,
authentication, multiple accounts, and sendmail-compatible usage.

%prep
%autosetup

%build
%configure
%make_build

%install
%make_install

rm -f %{buildroot}%{_infodir}/dir

%files
%license COPYING
%doc AUTHORS ChangeLog NEWS README
%{_bindir}/msmtp
%{_bindir}/msmtpd
%{_mandir}/man1/msmtp.1*
%{_mandir}/man1/msmtpd.1*
%{_infodir}/msmtp.info*
%{_datadir}/locale/*/LC_MESSAGES/msmtp.mo

%changelog
* Thu Jul 16 2026 Munevver Polat <munevver@example.com> - 1.8.25-1
- Initial RPM package for CentOS Stream 8
