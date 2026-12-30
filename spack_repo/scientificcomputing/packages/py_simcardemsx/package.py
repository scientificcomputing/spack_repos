# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)

from spack_repo.builtin.build_systems.python import PythonPackage

from spack.package import *


class PySimcardemsx(PythonPackage):
    """Next generation cardiac electro-mechanics solver based on FEniCSx"""

    homepage = "https://computationalphysiology.github.io/simcardemsx/"
    url = "https://github.com/ComputationalPhysiology/simcardemsx/archive/refs/tags/v0.4.1.tar.gz"
    git = "https://github.com/ComputationalPhysiology/simcardemsx.git"

    maintainers("finsberg")

    license("MIT", checked_by="finsberg")

    version("main", branch="main")
    version("0.1.0", sha256="bc29e2c4d4075b0fd9da4920be469c69c4ced13f5db442eb0dc36f16a5919269")
    version("0.1.1", sha256="d0ad5f3a8036df6b519acfb6cdfc2e5f9ce9ae2def13eb0335c3c60027bcb5d6")
    version("0.2.0", sha256="46fc55bfcba6445bea6387bce5b894708488504299ebd8f26b04c6b2439059c0")
    version("0.3.0", sha256="9246b5e67e9b023a052fff922e3a9e564377134e4e754e5a42c964c7f9348f00")
    version("0.3.1", sha256="aaea1e152de655743c3a2eba2298ae643d35f4fea1b503b207d6e173ab8395ec")
    version("0.4.0", sha256="37d83b52c7ff2ee124ae21e01b9fe4ce22d25581ffd8f2b58f686ad025acec75")
    version("0.4.1", sha256="c0a2f02614723efb04ffdd50c029b16821ed54b35008cdd4a58d23b92046d275")
    version("0.5.0", sha256="689b4603cbdfff8b0a2e5fb311ca3abef0e8ac1582100995007a6db274ee616b")

    depends_on("python@3.12:", type=("build", "run"))

    # pyproject.toml declares no build-backend, so pip falls back to setuptools.
    # The scikit-build-core/nanobind entries in build-system.requires are unused
    # (the package is pure Python).
    depends_on("py-setuptools@77.0.3:", type="build")
    depends_on("py-packaging@24.2:", type="build")

    depends_on("py-fenics-dolfinx+petsc4py", type=("build", "run"))
    depends_on("py-fenics-basix", type=("build", "run"))
    depends_on("py-fenics-ufl", type=("build", "run"))
    depends_on("py-mpi4py", type=("build", "run"))
    depends_on("py-numpy", type=("build", "run"))
    depends_on("py-scipy", type=("build", "run"))
    depends_on("py-toml", type=("build", "run"))
    depends_on("py-pydantic", type=("build", "run"))
    depends_on("py-pydantic-pint", type=("build", "run"))
    depends_on("py-pint", type=("build", "run"))

    depends_on("py-crossbridge@0.3.4:", type=("build", "run"))

    depends_on("py-fenicsx-pulse@0.11.1:", type=("build", "run"))
    depends_on("py-fenicsx-pulse@0.13.1:", type=("build", "run"), when="@0.3.1:")

    depends_on("py-fenicsx-beat@0.9.0:", type=("build", "run"))
    depends_on("py-fenicsx-beat@0.13.0:", type=("build", "run"), when="@0.3.0:")
    depends_on("py-fenicsx-beat@0.16.0:", type=("build", "run"), when="@0.3.1:")

    depends_on("py-gotranx@2.2.0:", type=("build", "run"))
    depends_on("py-gotranx@2.11.0:", type=("build", "run"), when="@0.3.1:")

    depends_on("py-io4dolfinx", type=("build", "run"))
    depends_on("py-io4dolfinx+h5py", type=("build", "run"), when="@0.2.0:")
