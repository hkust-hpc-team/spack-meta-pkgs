# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)

from spack.package import *
import spack.deptypes as dt


class BuildTools(Package):
    """Packages tagged as build-tools"""

    has_code = False
    version("master")
    depends_on("autoconf", type=dt.ALL_TYPES)
    depends_on("automake", type=dt.ALL_TYPES)
    depends_on("bazel", type=dt.ALL_TYPES)
    depends_on("binutils", type=dt.ALL_TYPES)
    depends_on("bison", type=dt.ALL_TYPES)
    depends_on("ccache", type=dt.ALL_TYPES)
    depends_on("cmake", type=dt.ALL_TYPES)
    depends_on("curl", type=dt.ALL_TYPES)
    depends_on("cvs", type=dt.ALL_TYPES)
    depends_on("doxygen", type=dt.ALL_TYPES)
    depends_on("flex", type=dt.ALL_TYPES)
    depends_on("gawk", type=dt.ALL_TYPES)
    depends_on("gettext", type=dt.ALL_TYPES)
    depends_on("git", type=dt.ALL_TYPES)
    depends_on("git-lfs", type=dt.ALL_TYPES)
    depends_on("gmake", type=dt.ALL_TYPES)
    depends_on("gnuconfig", type=dt.ALL_TYPES)
    depends_on("groff", type=dt.ALL_TYPES)
    depends_on("iwyu", type=dt.ALL_TYPES)
    depends_on("libtool", type=dt.ALL_TYPES)
    depends_on("libxcb", type=dt.ALL_TYPES)
    depends_on("libxcrypt", type=dt.ALL_TYPES)
    depends_on("m4", type=dt.ALL_TYPES)
    depends_on("meson", type=dt.ALL_TYPES)
    depends_on("ninja", type=dt.ALL_TYPES)
    depends_on("npm", type=dt.ALL_TYPES)
    depends_on("perl", type=dt.ALL_TYPES)
    depends_on("pkg-config", type=dt.ALL_TYPES)
    depends_on("pkgconf", type=dt.ALL_TYPES)
    depends_on("py-cython", type=dt.ALL_TYPES)
    depends_on("py-flit-core", type=dt.ALL_TYPES)
    depends_on("py-jupyter-packaging", type=dt.ALL_TYPES)
    depends_on("py-jupyter-server", type=dt.ALL_TYPES)
    depends_on("py-jupyterlab", type=dt.ALL_TYPES)
    depends_on("py-meson-python", type=dt.ALL_TYPES)
    depends_on("py-pip", type=dt.ALL_TYPES)
    depends_on("py-pythran", type=dt.ALL_TYPES)
    depends_on("py-setuptools", type=dt.ALL_TYPES)
    depends_on("py-setuptools-scm", type=dt.ALL_TYPES)
    depends_on("py-wheel", type=dt.ALL_TYPES)
    depends_on("python", type=dt.ALL_TYPES)
    depends_on("python-venv", type=dt.ALL_TYPES)
    depends_on("sccache", type=dt.ALL_TYPES)
    depends_on("scons", type=dt.ALL_TYPES)
    depends_on("sed", type=dt.ALL_TYPES)
    depends_on("subversion", type=dt.ALL_TYPES)
    depends_on("swig", type=dt.ALL_TYPES)
    depends_on("texinfo", type=dt.ALL_TYPES)
    depends_on("typescript", type=dt.ALL_TYPES)
    depends_on("xcb-proto", type=dt.ALL_TYPES)

    def do_stage(self):
        mkdirp(self.stage.source_path)

    def install(self, spec, prefix):
        with open(self.prefix.join("README.build-tools.txt"), "w") as f:
            f.write(
                "Meta-package for Spack tag [build-tools], mainly for Lmod loading\n"
            )
