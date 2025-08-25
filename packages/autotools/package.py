# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)

from spack.package import *
import spack.deptypes as dt


class Autotools(Package):
    """Meta-package for autotools build tools"""

    has_code = False
    version("master")
    depends_on("autoconf", type=dt.ALL_TYPES)
    depends_on("automake", type=dt.ALL_TYPES)
    depends_on("libtool", type=dt.ALL_TYPES)

    def do_stage(self):
        mkdirp(self.stage.source_path)

    def install(self, spec, prefix):
        with open(self.prefix.join("README.autotools.txt"), "w") as f:
            f.write(
                "Meta-package for autotools build tools\n"
            )
