import sys


def test_python_version():
    assert sys.version_info[:2] == (3, 12)


def test_virtual_environment():
    assert sys.prefix != sys.base_prefix
