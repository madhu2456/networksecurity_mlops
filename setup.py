"""Setuptools entry point for editable installs and legacy packaging."""

import sys

from setuptools import find_packages, setup

if len(sys.argv) == 1:
    sys.argv.append("--help")

setup(
    name="NetworkSecurity",
    version="0.0.1",
    packages=find_packages(),
)
