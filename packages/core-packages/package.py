# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)

from spack.package import *
import spack.deptypes as dt


class CorePackages(Package):
    """Packages tagged as core-packages"""

    has_code = False
    version("master")
    depends_on("binutils", type=dt.ALL_TYPES)
    depends_on("coreutils", type=dt.ALL_TYPES)
    depends_on("diffutils", type=dt.ALL_TYPES)
    depends_on("findutils", type=dt.ALL_TYPES)
    depends_on("gawk", type=dt.ALL_TYPES)
    depends_on("mbedtls", type=dt.ALL_TYPES)
    depends_on("openssh", type=dt.ALL_TYPES)
    depends_on("openssl", type=dt.ALL_TYPES)
    depends_on("patch", type=dt.ALL_TYPES)
    depends_on("tar", type=dt.ALL_TYPES)
    depends_on("zlib", type=dt.ALL_TYPES)

    def do_stage(self):
        mkdirp(self.stage.source_path)

    def install(self, spec, prefix):
        with open(self.prefix.join("README.core-packages.txt"), "w") as f:
            f.write(
                "Meta-package for Spack tag [core-packages], mainly for Lmod loading\n"
            )
