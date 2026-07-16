# CentOS 8 RPM Packaging

This repository contains RPM packaging work for:

* msmtp
* netflow2ng

The packages were built inside a CentOS Stream 8 Docker container and tested with DNF.

## Project Goals

* Build RPM packages from source code
* Generate both binary RPM and source RPM packages
* Verify installation using DNF
* Create a local DNF repository
* Validate package installation through the repository

---

## Environment

* Operating System: CentOS Stream 8
* Build Environment: Docker Container
* Package Manager: DNF
* RPM Build Tools:

  * rpm-build
  * rpmdevtools
  * rpmlint
  * createrepo_c

---

## Completed

### msmtp

* RPM spec file created
* Built successfully on CentOS Stream 8
* Installed successfully with DNF
* TLS support verified with GnuTLS
* Version 1.8.25 selected for compatibility with CentOS Stream 8 GnuTLS 3.6.16

Verification:

```bash
msmtp --version
```

Result:

```text
msmtp version 1.8.25
TLS/SSL library: GnuTLS
```

Generated packages:

* `RPMS/msmtp/msmtp-1.8.25-1.el8.x86_64.rpm`
* `SRPMS/msmtp-1.8.25-1.el8.src.rpm`

---

### netflow2ng

* RPM spec file created
* Built successfully on CentOS Stream 8
* Installed successfully with DNF
* ZeroMQ dependency resolved
* Systemd service file packaged
* Configuration file packaged
* Version 0.2.2 verified successfully

Verification:

```bash
netflow2ng --version
```

Result:

```text
netflow2ng v0.2.2
```

Generated packages:

* `RPMS/netflow2ng/netflow2ng-0.2.2-1.el8.x86_64.rpm`
* `SRPMS/netflow2ng-0.2.2-1.el8.src.rpm`

---

## Local DNF Repository

A local repository was created using:

```bash
createrepo_c localrepo
```

Repository configuration:

```ini
[localrepo]
name=Local RPM Repository
baseurl=file:///workspace/localrepo
enabled=1
gpgcheck=0
```

Repository metadata was generated successfully and DNF detected the repository.

Verification:

```bash
dnf repolist --enabled
```

Result:

```text
localrepo
```

---

## Repository Installation Test

The installed packages were removed:

```bash
dnf remove -y msmtp netflow2ng
```

Then reinstalled directly from the local repository:

```bash
dnf install -y \
  --disablerepo='*' \
  --enablerepo=localrepo,baseos,appstream,extras,powertools,epel \
  msmtp netflow2ng
```

DNF resolved and installed:

```text
msmtp       localrepo
netflow2ng  localrepo
```

Installed package verification:

```bash
rpm -q msmtp netflow2ng
```

Result:

```text
msmtp-1.8.25-1.el8.x86_64
netflow2ng-0.2.2-1.el8.x86_64
```

---

## Repository Structure

```text
.
├── README.md
├── SPECS
│   ├── msmtp.spec
│   └── netflow2ng.spec
├── RPMS
│   ├── msmtp
│   │   └── msmtp-1.8.25-1.el8.x86_64.rpm
│   └── netflow2ng
│       └── netflow2ng-0.2.2-1.el8.x86_64.rpm
├── SRPMS
│   ├── msmtp-1.8.25-1.el8.src.rpm
│   └── netflow2ng-0.2.2-1.el8.src.rpm
└── localrepo
    ├── msmtp-1.8.25-1.el8.x86_64.rpm
    ├── netflow2ng-0.2.2-1.el8.x86_64.rpm
    └── repodata
```

---

## Result

Successfully created, packaged, and tested RPM packages for:

* msmtp 1.8.25
* netflow2ng 0.2.2

Both packages can be installed through a local DNF repository on CentOS Stream 8.
