# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)

from spack_repo.builtin.build_systems.python import PythonPackage

from spack.package import *


class PyScifem(PythonPackage):
    """A collection of tools for scientific computing with a focus on finite element methods.
    The tools are written in Python and are intended to be used in conjunction with
    the py-fenics-dolfinx.
    """

    homepage = "https://scientificcomputing.github.io/scifem/"
    url = "https://github.com/scientificcomputing/scifem/archive/refs/tags/v0.7.0.tar.gz"
    git = "https://github.com/scientificcomputing/scifem.git"

    maintainers("finsberg", "jorgensd")

    license("MIT", checked_by="jorgensd")

    version("main", branch="main")
    version("0.16.1", sha256="ebf32cceafd5008aca49cbcbe9e122c8fc06ad299ccd96d701113727bd160695")
    version("0.14.0", sha256="a875311cdd21f1c6395be67c0220df2f03e52a3571041eb75deef0972d511cbb")
    version("0.7.0", sha256="016556573a05d2bebb983017c41427d906df870633d23e5bd9d68af8d4b81de2")
    version("0.6.0", sha256="548c9af8997537bc6830c898a9ffe7007dda16b5e40f3240c97e646cfd0a30b3")
    version("0.5.0", sha256="1e5978ab97889c2d6bad80e375c9db1b050bfb68c197eada17928e6908f15372")
    version("0.4.0", sha256="c4494008c974c3303de7d28d40e038478c4fc1c7c24b7117305bd552a2a1c5a4")
    version("0.20.0", sha256="6667062145621523c2d5f0e95c50b8e4f7f3cb8d13a21a288405507211283f5d")
    version("0.21.0", sha256="a9761f09dc1565a49f7fdebad0a2e85b4b7ceaf08fe05f59e00c530245f0748b")
    version("0.24.0", sha256="8fc451c735fc09fb9fcf1bc1228b02330d7f10d0d2477aa437afdb6f9fd10d47")
    version("0.25.0", sha256="ca6e0a4d0c54d531f78df1f5af9f1c7464ccbe96d02826ec6023628069994a70")
    version("0.26.0", sha256="f0f755618d830db20569874eb0b94480276512b8108f347701d4b15a75259ef7")
    version("0.27.0", sha256="07df6813c5da0583d25de06e2dd6d00c76ff3d1e61c13b9c024dd93892792105")
    version("0.27.1", sha256="c3d9a95bfa415eb7ce512738ddb430e31d8117edf21dd48858c3400b80d4a86a")
    version("0.28.0", sha256="a0a997e336156f616f344ab1d20356560f513287e8b41a6c35bb00b3eeaf1b01")

    variant("adios2", default=False, description="ADIOS2 support")
    variant("petsc", default=False, description="PETSc support")
    variant("biomed", default=False, description="Biomedical imaging support")
    variant("hdf5", default=False, description="HDF5 support")
    variant("gmsh", default=True, when="@0.24:", description="Gmsh support")

    depends_on("python@3.12:", when="@0.27:", type=("build", "run"))
    depends_on("python@3.10:", type=("build", "run"))

    depends_on("cxx", type="build")
    depends_on("py-nanobind@2:", type="build")
    depends_on("py-scikit-build-core+pyproject", type="build")
    depends_on("py-setuptools@42:", type="build")
    depends_on("cmake@3.21:", type="build")

    depends_on("py-scipy", when="@0.20:", type=("build", "run"))

    depends_on("fenics-dolfinx@main", when="@main", type=("build", "link"))
    depends_on("fenics-dolfinx@0.11:", when="@0.20:", type=("build", "link"))
    depends_on("fenics-dolfinx@:0.10", when="@:0.19", type=("build", "link"))
    depends_on("fenics-dolfinx@0.9:", when="@0.4:", type=("build", "link"))
    depends_on("fenics-basix@main", when="@main", type=("build", "link"))
    depends_on("fenics-basix@0.9:", when="@0.4:", type=("build", "link"))

    depends_on("py-fenics-dolfinx@0.11:", when="@0.20:", type=("build", "run"))
    depends_on("py-fenics-dolfinx@:0.10", when="@:0.19", type=("build", "run"))
    depends_on("py-fenics-dolfinx@0.9:", when="@0.4:", type=("build", "run"))
    depends_on("py-fenics-dolfinx@main", when="@main", type=("build", "run"))
    depends_on("py-fenicsx-compat@0.2:", when="@0.27:", type=("build", "run"))
    depends_on("py-fenicsx-compat@main", when="@main", type=("build", "run"))
    depends_on("py-numpy", type=("build", "run"))
    depends_on("py-packaging", type=("build", "run"))

    with when("+adios2"):
        depends_on("adios2+python", type=("build", "run"))

    with when("+petsc"):
        depends_on("py-petsc4py", type=("build", "run"))
        depends_on("py-fenics-dolfinx+petsc4py", type=("build", "run"))

    with when("+biomed"):
        depends_on("py-nibabel", type=("build", "run"))

    with when("+hdf5"):
        depends_on("py-h5py+mpi", when="+hdf5", type=("build", "run"))

    with when("+gmsh"):
        # Use the source-built gmsh (it ships gmsh.py and puts it on PYTHONPATH) rather
        # than py-gmsh, whose PyPI wheel links against system X11/GL libraries.
        depends_on("gmsh+opencascade+shared~fltk", type=("build", "run"))
