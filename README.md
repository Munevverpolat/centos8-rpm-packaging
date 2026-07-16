# CentOS 8 RPM Packaging

This repository contains RPM packaging work for:

* msmtp
* netflow2ng

The packages are built inside a CentOS Stream 8 Docker container and tested with DNF.

## Current Status

### msmtp

* RPM spec file created
* Built on CentOS Stream 8
* Installed successfully with DNF
* TLS support verified with GnuTLS
* msmtp 1.8.25 selected for compatibility with CentOS 8 GnuTLS 3.6.16

Generated packages:

* `RPMS/msmtp/msmtp-1.8.25-1.el8.x86_64.rpm`
* `SRPMS/msmtp-1.8.25-1.el8.src.rpm`

Installation test:

```bash
dnf install -y RPMS/msmtp/msmtp-1.8.25-1.el8.x86_64.rpm
rpm -q msmtp
msmtp --version
```

## Pending

* Create the netflow2ng RPM package
* Create a local DNF repository
* Test repository-based installation for both packages
```
