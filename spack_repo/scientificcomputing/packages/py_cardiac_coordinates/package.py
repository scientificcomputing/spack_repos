# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)

from spack_repo.builtin.build_systems.python import PythonPackage

from spack.package import *


class PyCardiacCoordinates(PythonPackage):
    """Biventricular cardiac coordinates (a dolfinx port of Cobiveco and CobivecoX)"""

    homepage = "https://computationalphysiology.github.io/cardiac-coordinates/"
    url = "https://github.com/ComputationalPhysiology/cardiac-coordinates/archive/refs/tags/v0.1.0.tar.gz"
    git = "https://github.com/ComputationalPhysiology/cardiac-coordinates.git"

    maintainers("finsberg")

    license("Apache-2.0", checked_by="finsberg")

    version("main", branch="main")
    version("0.1.0", sha256="b5d150b6e5afdb378d056ea5c681984dfc330ca6766f8eeada7b14db3b614e79")
    version("0.5.0.dev0", sha256="54281e53c6304252cf5a6175d3a8efb06bfc696c3b5606bd42814ca4f0be506d")

    variant(
        "cobiveco-files",
        default=False,
        description="Read Cobiveco/CobivecoX input folders (VTK files via pyvista)",
    )

    depends_on("python@3.12:", type=("build", "run"))

    depends_on("py-setuptools@77.0.3:", type="build")

    depends_on("py-fenics-dolfinx@0.10:+petsc4py", type=("build", "run"))
    depends_on("py-fenics-basix", type=("build", "run"))
    depends_on("py-fenics-ufl", type=("build", "run"))
    depends_on("py-mpi4py", type=("build", "run"))
    depends_on("py-io4dolfinx@2.2.0:", type=("build", "run"))
    depends_on("py-numpy", type=("build", "run"))
    depends_on("py-scipy", type=("build", "run"))

    with when("+cobiveco-files"):
        depends_on("py-pyvista", type=("build", "run"))
        depends_on("py-io4dolfinx+pyvista", type=("build", "run"))
