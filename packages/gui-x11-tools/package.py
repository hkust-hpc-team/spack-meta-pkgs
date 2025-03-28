# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)

from spack.package import *
import spack.deptypes as dt


class GuiX11Tools(Package):
    """Packages tagged as core-packages"""

    has_code = False
    version("master")
    
    depends_on("atk", type=dt.ALL_TYPES)
    depends_on("at-spi2-atk", type=dt.ALL_TYPES)
    depends_on("at-spi2-core", type=dt.ALL_TYPES)
    depends_on("cairo", type=dt.ALL_TYPES)
    depends_on("glx", type=dt.ALL_TYPES)
    depends_on("glew", type=dt.ALL_TYPES)
    depends_on("gtkplus", type=dt.ALL_TYPES)
    depends_on("mesa", type=dt.ALL_TYPES)
    depends_on("pango", type=dt.ALL_TYPES)
    depends_on("qt", type=dt.ALL_TYPES)

    def do_stage(self):
        mkdirp(self.stage.source_path)

    def install(self, spec, prefix):
        with open(self.prefix.join("README.gui-x11-tools.txt"), "w") as f:
            f.write(
                "Meta-package for Spack tag [gui-x11-tools], mainly for Lmod loading\n"
            )
