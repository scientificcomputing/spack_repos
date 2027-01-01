# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)

from spack_repo.builtin.build_systems.python import PythonPackage

from spack.package import *


class PyFenicsxPulse(PythonPackage):
    """Library to run cardiac mechanics simulations in FEniCSx"""

    homepage = "https://finsberg.github.io/fenicsx-pulse/"
    url = "https://github.com/finsberg/fenicsx-pulse/archive/refs/tags/v0.6.0.tar.gz"
    git = "https://github.com/finsberg/fenicsx-pulse.git"

    maintainers("finsberg")

    license("MIT", checked_by="finsberg")

    version("main", branch="main")
    version("0.6.0", sha256="fddfb2fa554e6537b8205a1a7806549fbbd5b55cb913338387f54f27bef87818")
    version("0.6.1", sha256="3f335f502f40e4e0d640b981f4add3abcd642e27aa911d9c72b4baafeb04b5b7")
    version("0.7.0", sha256="ead5eee4f430f7ab8b3a6cf4608b12088f7d8768da5bf22c3addca02648d4d9e")
    version("0.8.0", sha256="f036cc045f36ab0d18fbac839135f80f2b573a6b99b4e23363dddda1a10dfcb5")
    version("0.9.0", sha256="819e0f35c1005f804b190d408228942a0b0d1d0167a382d19492974f358f9808")
    version("0.11.1", sha256="c67f9977c4dfcbcf452af11e203f61c15b483959e3d5b75d4d73f839fb7abdfb")
    version("0.12.0", sha256="a193ab5130415a84e649250ae1af35a4a2c48273e403e23fb7e609aacd61509b")
    version("0.13.0", sha256="58cc487b32efafff24ce7c764920750be2b43d23d608c12cdce62fca3b86f06e")
    version("0.13.2", sha256="596d92545ae3d13552d51373f5ddd9c5c2345a8cd155bd3912894390fa31137c")
    version("0.14.0", sha256="8106eb7e96c5a2b841eccb2acdf7e78f27bd1d6a6f99fab7fdb524a30a8295b9")
    version("0.15.0", sha256="da03884e2aa6e1b3b9960ee8dde26f7ebe979816db1ba7cf5662f88ce93299c9")

    variant(
        "cardiac-geometries", default=True, description="Add cardiac geometries as a dependency"
    )
    variant("circulation", default=True, description="Add circulation models as a dependency")

    depends_on("python@3.10:", type=("build", "run"))

    depends_on("py-setuptools@42:", type="build")

    depends_on("py-fenics-dolfinx +petsc4py", type=("build", "run"))
    depends_on("py-fenics-basix", type=("build", "run"))
    depends_on("py-fenics-ufl", type=("build", "run"))
    depends_on("py-mpi4py", type=("build", "run"))
    depends_on("py-scifem", type=("build", "run"))
    depends_on("petsc+mumps", type=("build", "run"))
    depends_on("py-numpy", type=("build", "run"))
    depends_on("py-packaging", type=("build", "run"))
    depends_on("py-rich", type=("build", "run"))
    depends_on("py-pint", type=("build", "run"))
    depends_on("py-scipy", type=("build", "run"))
    depends_on("py-rich-argparse", type=("build", "run"))

    with when("+cardiac-geometries"):
        depends_on("py-cardiac-geometriesx", type=("build", "run"))

    with when("+circulation"):
        depends_on("py-circulation", type=("build", "run"))
