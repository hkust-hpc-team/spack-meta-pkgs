# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)

from spack.package import *
from spack_repo.builtin.build_systems.generic import Package


class BuildTools(Package):
    """Packages tagged as build-tools"""

    has_code = False
    version("master")
    for tool in (
        "autoconf", "automake", "bazel", "binutils", "bison", "ccache", "cmake",
        "curl", "cvs", "doxygen", "flex", "gawk", "gettext", "git", "git-lfs",
        "gmake", "gnuconfig", "groff", "iwyu", "libtool", "libxcb", "libxcrypt",
        "m4", "meson", "ninja", "npm", "perl", "pkg-config", "pkgconf", "py-cython",
        "py-flit-core", "py-jupyter-packaging", "py-jupyter-server", "py-jupyterlab",
        "py-meson-python", "py-pip", "py-pythran", "py-setuptools", "py-setuptools-scm",
        "py-wheel", "python", "python-venv", "sccache", "scons", "sed", "subversion",
        "swig", "texinfo", "typescript", "xcb-proto",
    ):
        depends_on(tool, type=("build", "link", "run", "test"))

    def do_stage(self):
        mkdirp(self.stage.source_path)

    def install(self, spec, prefix):
        with open(self.prefix.join("README.build-tools.txt"), "w") as f:
            f.write(
                "Meta-package for Spack tag [build-tools], mainly for Lmod loading\n"
            )
