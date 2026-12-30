# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)

from spack_repo.builtin.build_systems.python import PythonPackage

from spack.package import *


class PyDolfinxAdjoint(PythonPackage):
    """Automatic differentiation compatible with DOLFINx, built on
    pyadjoint's tape-based algorithmic differentiation.
    """

    homepage = "https://scientificcomputing.github.io/dolfinx-adjoint/"
    url = "https://github.com/scientificcomputing/dolfinx-adjoint/archive/refs/tags/v0.3.0.tar.gz"
    git = "https://github.com/scientificcomputing/dolfinx-adjoint.git"

    maintainers("finsberg", "jorgensd")

    license("MIT", checked_by="jorgensd")

    version("main", branch="main")
    version("0.3.0", sha256="aa9b2564a4e607be97c276a8986a23e4ea349f85dc8ffa28dfb33624d706f865")
    version("0.4.0", sha256="d41e9f47fbe5ae67d3a8fa210c620d49eb1bbdef721610e72fc1ebdd96a368e4")
    version("0.4.1", sha256="0ef03056ab5e43839be11dcc073ce1756d3d55ba1feb23bedf2e5e55d140eda7")
    version("0.4.2", sha256="09b6ac26202057e4097a0adcb2eeea7c7dc1566de4d444db8c418f5d52ef8841")

    variant("scifem", default=False, description="Enable scifem support")
    variant("fenicsx-ii", default=False, description="Enable fenicsx_ii support")
    variant("moola", default=False, description="Enable moola optimisation backend support")
    variant("petsc", default=True, description="Enable petsc support")

    depends_on("python@3.10:", type=("build", "run"))

    depends_on("py-fenics-dolfinx@0.11:", when="@0.3:", type=("build", "run"))
    depends_on("py-fenics-dolfinx@main", when="@main", type=("build", "run"))
    depends_on("py-pyadjoint@main", type=("build", "run"))
    depends_on("py-packaging@24.2:", type=("build", "run"))
    depends_on("py-fenicsx-compat@0.4:", when="@0.4:", type=("build", "run"))
    depends_on("py-fenicsx-compat@main", when="@main", type=("build", "run"))
    # Disk checkpointing storage; built with MPI for a single shared checkpoint file
    depends_on("py-h5py+mpi", when="@0.4:", type=("build", "run"))
    depends_on("py-h5py+mpi", when="@main", type=("build", "run"))
    depends_on("py-typing-extensions", when="^python@:3.10", type=("build", "run"))
    depends_on("py-setuptools@42:", type="build")

    with when("+petsc"):
        depends_on("py-petsc4py", type=("build", "run"))
        depends_on("py-fenics-dolfinx+petsc4py", type=("build", "run"))

    # Released scifem/fenicsx-ii do not track the dolfinx@main API
    with when("+scifem"):
        depends_on("py-scifem", type=("build", "run"))
        depends_on("py-scifem@main", when="@main", type=("build", "run"))

    with when("+fenicsx-ii"):
        depends_on("py-fenicsx-ii", type=("build", "run"))
        depends_on("py-fenicsx-ii@main", when="@main", type=("build", "run"))

    with when("+moola"):
        depends_on("py-moola@0.1.6:", type=("build", "run"))
