# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)

from spack_repo.builtin.build_systems.python import PythonPackage

from spack.package import *


class PyOdezoo(PythonPackage):
    """Curated registry of ODE models (CellML and gotranx .ode), fetched and verified by sha256"""

    homepage = "https://computationalphysiology.github.io/odezoo/"
    # Use the sdist, not the GitHub tarball: its registry.json records the commit it was built
    # from, which odezoo needs to download models from its own mirror. A build from the GitHub
    # tarball cannot find that commit, and models without an upstream source cannot be fetched.
    pypi = "odezoo/odezoo-0.4.1.tar.gz"
    git = "https://github.com/ComputationalPhysiology/odezoo.git"

    maintainers("finsberg")

    license("MIT", checked_by="finsberg")

    version("main", branch="main")
    version("0.1.0", sha256="5e2769a36c8febfe51e7f443ea4ccfb644e726fa6e3569801a9e528bc5af16ef")
    version("0.2.0", sha256="cca216f59174dc55c0e0caae084a427d770ef14aeab52f7c15c111e2a4bc8c5a")
    version("0.3.0", sha256="1681966d9fc458d18e675d02212bf10ae94e4df0dfc3c7387d79f9046ad7b4a0")
    version("0.4.0", sha256="fd06da381ce77a906ac982510760700e6e74d81a73015e2f54b777df10b2b80a")
    version("0.4.1", sha256="0ab68a7913f56b34737bb12bafcb6754e9457d71726819bbc07a38487c68fa17")

    variant(
        "compose",
        default=False,
        when="@0.3.0:",
        description="Compose models with gotranx (registry add composition, registry check)",
    )

    depends_on("python@3.11:", type=("build", "run"))

    depends_on("py-hatchling", type="build")

    depends_on("py-rich@13:", type=("build", "run"))

    with when("+compose"):
        depends_on("py-gotranx@2.11:", type=("build", "run"))
