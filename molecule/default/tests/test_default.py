import os

import testinfra.utils.ansible_runner

testinfra_hosts = testinfra.utils.ansible_runner.AnsibleRunner(
    os.environ["MOLECULE_INVENTORY_FILE"]).get_hosts("all")


def test_hosts_file(host):
    f = host.file("/etc/hosts")

    assert f.exists
    assert f.user == "root"
    assert f.group == "root"


def test_pritunl_installed(host):
    assert host.package("pritunl").is_installed
    assert host.package("mongodb-org").is_installed


def test_pritunl_layout(host):
    assert host.file("/usr/bin/pritunl").exists
    assert host.file("/usr/bin/mongod").exists
    assert host.file("/etc/mongod.conf").exists
