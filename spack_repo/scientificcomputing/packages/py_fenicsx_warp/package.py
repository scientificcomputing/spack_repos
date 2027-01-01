# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)

from spack_repo.builtin.build_systems.python import PythonPackage

from spack.package import *


class PyFenicsxWarp(PythonPackage):
    """Volumetric mesh generation of cardiac geometries by template warping in FEniCSx"""

    homepage = "https://computationalphysiology.github.io/fenicsx-warp/"
    url = "https://github.com/ComputationalPhysiology/fenicsx-warp/archive/refs/tags/v0.3.1.tar.gz"
    git = "https://github.com/ComputationalPhysiology/fenicsx-warp.git"

    maintainers("finsberg")

    license("MIT", checked_by="finsberg")

    version("main", branch="main")
    version("0.2.0", sha256="7773ca326bb25fa2c4bdd70e34000c8877a027df0cf333a9ddac292731392e62")
    version("0.2.1", sha256="325a827a172c6d6cb970b1b38dc9d3c015429fe11e4dbbba835a3e16e115cf49")
    version("0.3.0", sha256="95725e943bba5788c4e7a6feb4275f8ab8efdcaa63d0abde6a322e002c5914ae")
    version("0.3.1", sha256="c500b867945e9734f9d0e7dd859c5ac6c97f8873327575a8b19025381c2ab4ed")
    version("0.3.2", sha256="18b233792a8b856f8519bf6cea7f83481afe619ec1a4be3add9dc0e638f8e742")

    depends_on("python@3.10:", type=("build", "run"))

    depends_on("py-setuptools@61.2:", type="build")

    depends_on("py-fenics-dolfinx@0.10:+petsc4py", type=("build", "run"))
    depends_on("py-fenics-ufl", type=("build", "run"))
    # The default direct solve uses MUMPS when PETSc has it
    depends_on("petsc+mumps", type=("build", "run"))
    depends_on("py-gmsh", type=("build", "run"))
    depends_on("py-numpy", type=("build", "run"))
    depends_on("py-scipy", type=("build", "run"))

    # NVIDIA Warp also installs a top-level `warp` module
    conflicts("py-warp-lang")
