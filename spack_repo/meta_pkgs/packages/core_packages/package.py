# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)

from spack.package import *
from spack_repo.builtin.build_systems.generic import Package


class CorePackages(Package):
    """Packages tagged as core-packages"""

    has_code = False
    version("master")
    depends_on("binutils", type=("build", "link", "run", "test"))
    depends_on("coreutils", type=("build", "link", "run", "test"))
    depends_on("diffutils", type=("build", "link", "run", "test"))
    depends_on("findutils", type=("build", "link", "run", "test"))
    depends_on("gawk", type=("build", "link", "run", "test"))
    depends_on("mbedtls", type=("build", "link", "run", "test"))
    depends_on("openssh", type=("build", "link", "run", "test"))
    depends_on("openssl", type=("build", "link", "run", "test"))
    depends_on("patch", type=("build", "link", "run", "test"))
    depends_on("tar", type=("build", "link", "run", "test"))
    depends_on("zlib", type=("build", "link", "run", "test"))

    def do_stage(self):
        mkdirp(self.stage.source_path)

    def install(self, spec, prefix):
        with open(self.prefix.join("README.core-packages.txt"), "w") as f:
            f.write(
                "Meta-package for Spack tag [core-packages], mainly for Lmod loading\n"
            )
