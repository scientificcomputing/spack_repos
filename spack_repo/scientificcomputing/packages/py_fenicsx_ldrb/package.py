# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)

from spack_repo.builtin.build_systems.python import PythonPackage

from spack.package import *


class PyFenicsxLdrb(PythonPackage):
    """Library to run cardiac EP simulations in FEniCSx"""

    homepage = "https://finsberg.github.io/fenicsx-ldrb/"
    url = "https://github.com/finsberg/fenicsx-ldrb/archive/refs/tags/v0.1.17.tar.gz"
    git = "https://github.com/finsberg/fenicsx-ldrb.git"

    maintainers("finsberg")

    license("MIT", checked_by="finsberg")

    version("main", branch="main")
    version("0.1.17", sha256="19ce4660b9711d2efb2f9109d0bc6380eb9f2359a43f8f85f4207ee63f79f30c")
    version("0.1.19", sha256="baf593da0ca38e7dfdad807bd62a1ff411dc86a0c094ae978cff2ec055f6c2e2")
    version("0.3.0", sha256="a5f70338ee97642ab5a18b509166062137dc612f3a43e63ca79316b9c08472c8")
    version("0.5.0", sha256="a9a47af4e261a3f63498d9b18c1d52c22adebba26e3328cf9e87b6849b0cf87e")
    version("0.7.0", sha256="6d647a5d2a410bf4399e10f997cc29341f2c86c3f8c0fb4a224f33fcd93243f0")
    version("0.7.2", sha256="4f80c64a9c05609f3d3b92bc5ddbb5b220898c6aef8d9be0503eb580ca771cc6")

    depends_on("python@3.10:", type=("build", "run"))

    depends_on("py-setuptools@42:", type="build")

    depends_on("py-io4dolfinx+adios2+xdmf", type=("build", "run"), when="@0.1.19:")
    depends_on("py-adios4dolfinx", type=("build", "run"), when="@:0.1.17")

    depends_on("py-fenics-dolfinx+petsc4py", type=("build", "run"))
    depends_on("py-fenics-basix", type=("build", "run"))
    depends_on("py-fenics-ufl", type=("build", "run"))
    depends_on("py-mpi4py", type=("build", "run"))
    depends_on("petsc+mumps", type=("build", "run"))
    depends_on("py-numpy", type=("build", "run"))
    depends_on("py-numba", type=("build", "run"))
    depends_on("py-scipy", type=("build", "run"))
