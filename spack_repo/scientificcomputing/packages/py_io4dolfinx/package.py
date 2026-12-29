# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)

from spack_repo.builtin.build_systems.python import PythonPackage

from spack.package import *


class PyIo4dolfinx(PythonPackage):
    """io4dolfinx is an extension for py-fenics-dolfinx that
    provides advanced input/output capabilities.
    It focuses on N-to-M checkpointing (writing data on N processors,
    reading on M processors) and supports reading/writing various mesh
    formats using interchangeable backends.
    """

    homepage = "https://scientificcomputing.github.io/io4dolfinx/"
    url = "https://github.com/scientificcomputing/io4dolfinx/archive/refs/tags/v1.1.0.tar.gz"
    git = "https://github.com/scientificcomputing/io4dolfinx.git"

    maintainers("finsberg", "jorgensd")

    license("MIT", checked_by="jorgensd")

    version("main", branch="main")
    version("1.1.2", sha256="592954e9ef4942fef966cba49b131213ff105fa473dd26912c1d2a22fb2392d3")
    version("1.1.0", sha256="3641d72083858d5ae0672a16cb11dc6fd792a117cbc2281be307ffc47a91fcb2")
    version("1.2.0", sha256="2da5fb02998cef9203c2da75a6280231ff66bc044557e6816148e968fcbf53b7")
    version("1.3.0", sha256="aa9d78c7b56eaf758104576200bd600e985dedbeb37f4fbf30f09ac5481e9c83")
    version("1.4.0", sha256="16d6fdf9d2e5b6f250e6b8833bb1018344c71262bebb30f3ba355262ce9d7b73")
    version("1.5.0", sha256="dc773fc6e76dc320fa34d33ba21b7d95c9178a269244f97c1ed985ed16a63674")
    version("2.1.0", sha256="99c463bbd524502c32661dc786f425fe8ee3168ae15b11e10063baec3b175718")
    version("2.2.0", sha256="1ab3119fa52863e66e830458689fb4d6bd7984452dac1fedef67193e36a00249")
    version("2.2.1", sha256="4c9a7c09a6da0c85ffc87cea9bdc0f7ba1bfa8674367f72c566789f0ef9e0a87")
    version("2.4.0", sha256="e1d48ee8a964730895ca4135bfc7cddff8d2f7ac123c02e72d969e6518450955")

    variant("adios2", default=True, description="ADIOS2 backend support")
    variant("h5py", default=True, description="H5Py backend support")
    variant("xdmf", default=True, description="XDMF backend support")
    variant("vtkhdf", default=True, description="VTKHDF backend support")
    variant("pyvista", default=True, description="Pyvista backend support")

    depends_on("python@3.10:", type=("build", "run"))

    depends_on("cxx", type="build")

    depends_on("py-fenics-dolfinx@0.10:", when="@1.1:", type=("build", "run"))
    depends_on("py-fenics-dolfinx@main", when="@main", type=("build", "run"))
    depends_on("py-fenicsx-compat@0.3:", when="@1.5:", type=("build", "run"))
    depends_on("py-fenicsx-compat@main", when="@main", type=("build", "run"))
    depends_on("py-numpy", type=("build", "run"))
    depends_on("py-packaging", type=("build", "run"))
    depends_on("py-setuptools@42:", type="build")

    with when("+adios2"):
        depends_on("adios2@2.9:+python+hdf5+mpi", type=("build", "run"))
        depends_on(
            "hdf5@1.12:", type=("build", "run")
        )  # NOTE: Remove when https://github.com/spack/spack-packages/issues/3566 is resolved
    with when("+h5py"):
        depends_on("py-h5py+mpi", type=("build", "run"))

    with when("+vtkhdf"):
        depends_on("py-h5py+mpi", type=("build", "run"))

    with when("+xdmf"):
        depends_on("py-h5py+mpi", type=("build", "run"))

    with when("+pyvista"):
        depends_on("py-pyvista", type=("build", "run"))
