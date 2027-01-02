sa-vpn-pritunl
==============

[![Build Status](https://github.com/softasap/sa-vpn-pritunl/workflows/CI/badge.svg?event=push)](https://github.com/softasap/sa-vpn-pritunl/actions?query=workflow%3ACI)

Installs [pritunl](https://www.pritunl.com/) — an OpenVPN-compatible VPN
server with a MongoDB-backed web UI — from the vendor repositories, along
with its `mongodb-org` database and the `openvpn` binary pritunl drives.

Supported platforms: Ubuntu (jammy, noble), Debian (bookworm, trixie),
Rocky Linux 9 (pritunl + mongodb-org from the vendor repos, openvpn from
EPEL 9). Alpine is NOT supported (no musl packages upstream).

Example of use: check box-example

Simple:

```YAML
  roles:
    - {
        role: "sa-vpn-pritunl"
      }
```

Advanced:

```YAML
  roles:
    - {
        role: "sa-vpn-pritunl",
        pritunl_mongo_version: "8.0"
      }
```

After convergence, finish the setup in the web UI (`https://<box>/`,
default port 443) using the setup key:

```bash
pritunl setup-key
```

Role variables (defaults, see `defaults/main.yml`):

| Variable | Default | Purpose |
|----------|---------|---------|
| `pritunl_apt_repo_url` | `https://repo.pritunl.com/stable/apt` | pritunl apt repo (suite = distro release) |
| `pritunl_yum_repo_url` | `https://repo.pritunl.com/stable/yum/rockylinux/9` | pritunl yum repo on EL9 |
| `pritunl_gpg_key_url` | pritunl/pgp master key | signing key for the pritunl repo |
| `pritunl_mongo_version` | `8.0` | mongodb-org major version (repo suite selector) |
| `pritunl_mongo_apt_ubuntu_url` / `pritunl_mongo_apt_debian_url` | repo.mongodb.org apt urls | mongodb-org apt repos (per-release suites) |
| `pritunl_mongo_yum_url` | repo.mongodb.org redhat/9 url | mongodb-org yum repo on EL9 |
| `pritunl_mongo_gpg_key_url` | mongodb server-<version> key | signing key for the mongodb repo |
| `pritunl_packages` | pritunl, openvpn | packages installed from the pritunl repo / EPEL |
| `pritunl_mongo_packages` | mongodb-org | database server packages |

Repository notes
----------------

The pritunl apt repo serves the noble, jammy, bookworm and trixie dists;
the yum repo serves almalinux/rockylinux/oraclelinux 8/9/10 — all verified
reachable at migration time. mongodb-org 8.0 covers noble, trixie and
redhat/9 (7.0 has no noble dist). The legacy keyserver key (`CF8E292A`)
and the centos/7 yum repo are gone — the role uses the pritunl GPG key
from the pritunl/pgp GitHub master branch with `signed-by` (apt) /
`gpgkey` (yum).

Molecule testing
----------------

Default scenario (libvirt/KVM, local): `make molecule-libvirt`
(= `MOLECULE_TEST_ROLE=sa-vpn-pritunl poetry run molecule test -s default`)
across ubuntu2404, debian13 and rocky9. Docker scenario (CI):
`make molecule-docker` — geerlingguy ubuntu2404/ubuntu2604 containers with
the safe cgroup-v2 recipe; acceptance there is package + config layout +
`pritunl version` only (mongo/pritunl daemons are not exercised in CI
containers). The default-scenario verify additionally proves pritunl and
mongod services running and enabled, the web UI listener on 443/tcp and an
HTTPS probe against `https://127.0.0.1/` returning a sane HTTP code — the
workability bar for a VPN concentrator whose full data path needs real
orchestration beyond molecule scope.

Copyright and license
---------------------

Code is dual licensed under the [BSD 3 clause] (https://opensource.org/licenses/BSD-3-Clause) and the [MIT License] (http://opensource.org/licenses/MIT). Choose the one that suits you best.

Reach us:

Subscribe for roles updates at [FB] (https://www.facebook.com/SoftAsap/)

Join gitter discussion channel at [Gitter](https://gitter.im/softasap)

Discover other roles at  http://www.softasap.com/roles/registry_generated.html

visit our blog at http://www.softasap.com/blog/archive.html
