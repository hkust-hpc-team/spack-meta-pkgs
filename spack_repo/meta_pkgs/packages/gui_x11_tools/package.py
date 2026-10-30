# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)

from spack.package import *
from spack_repo.builtin.build_systems.generic import Package


class GuiX11Tools(Package):
    """Packages tagged as core-packages"""

    has_code = False
    version("master")
    
    depends_on("atk", type=("build", "link", "run", "test"))
    depends_on("at-spi2-atk", type=("build", "link", "run", "test"))
    depends_on("at-spi2-core", type=("build", "link", "run", "test"))
    depends_on("cairo", type=("build", "link", "run", "test"))
    depends_on("glx", type=("build", "link", "run", "test"))
    depends_on("glew", type=("build", "link", "run", "test"))
    depends_on("gtkplus", type=("build", "link", "run", "test"))
    depends_on("mesa", type=("build", "link", "run", "test"))
    depends_on("pango", type=("build", "link", "run", "test"))
    depends_on("qt", type=("build", "link", "run", "test"))

    def do_stage(self):
        mkdirp(self.stage.source_path)

    def install(self, spec, prefix):
        with open(self.prefix.join("README.gui-x11-tools.txt"), "w") as f:
            f.write(
                "Meta-package for Spack tag [gui-x11-tools], mainly for Lmod loading\n"
            )
