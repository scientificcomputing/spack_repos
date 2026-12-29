# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)

from spack_repo.builtin.build_systems.python import PythonPackage

from spack.package import *


class PyCrossbridge(PythonPackage):
    """Cardiac crossbridge models"""

    homepage = "https://computationalphysiology.github.io/crossbridge"
    url = "https://github.com/ComputationalPhysiology/crossbridge/archive/refs/tags/v0.3.0.tar.gz"
    git = "https://github.com/ComputationalPhysiology/crossbridge.git"

    maintainers("finsberg")

    license("MIT", checked_by="finsberg")

    version("main", branch="main")
    version("0.3.0", sha256="e09d0a37b7b9c777c6a244bca7be315292e6ea95a56506c280490ca20ee97b9b")
    version("0.2.0", sha256="c71335c8a49734a93cf3730160f0d552627c2c207d9505cbfe34669d5f4467fe")
    version("0.4.0", sha256="0bdb1d229b344bf82cc78f345fe9e16ed99dbd2c4cf1008a74eeb76d77db8935")
    version("0.5.0", sha256="bbad5e67df439ee68aa043d3222f536869b23d10269280d8540a8b7772ac7923")
    version("0.6.0", sha256="70573c8a90156bac0a45a2eb95623325a4a5b8dc790e6b936645ec467d553d59")
    version("0.7.0", sha256="792c951056514d76e458a0eddf8c7d99f3439b1600e4c21a5ec1ff98a70a1ea1")
    version("0.9.0", sha256="00f5f8cc4a91b7acc5fee3190523465eb1f6e18fe7e758d6070951e2604cde77")

    variant(
        "fast",
        default=False,
        when="@0.3.0:",
        description="Use numba to speed up batched linear algebra",
    )

    # Python version and Build backend
    depends_on("python@3.11:", type=("build", "run"))
    depends_on("py-setuptools@61.0.0:", type="build")
    depends_on("py-wheel", type="build")

    # Core dependencies
    depends_on("py-numpy", type=("build", "run"))
    depends_on("py-scipy", type=("build", "run"))

    with when("+fast"):
        depends_on("py-numba", type=("build", "run"))
