# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)

# ----------------------------------------------------------------------------
# If you submit this package back to Spack as a pull request,
# please first remove this boilerplate and all FIXME comments.
#
# This is a template package file for Spack.  We've put "FIXME"
# next to all the things you'll want to change. Once you've handled
# them, you can save this file and test your package like this:
#
#     spack install py-ukb-atlas
#
# You can edit this file again by typing:
#
#     spack edit py-ukb-atlas
#
# See the Spack documentation for more information on packaging.
# ----------------------------------------------------------------------------

from spack_repo.builtin.build_systems.python import PythonPackage

from spack.package import *


class PyUkbAtlas(PythonPackage):
    """Biventricular atlas of the heart based on the UK Biobank dataset."""

    homepage = "https://computationalphysiology.github.io/ukb-atlas"
    git = "https://github.com/ComputationalPhysiology/ukb-atlas.git"
    url = "https://github.com/ComputationalPhysiology/ukb-atlas/archive/refs/tags/v0.12.0.tar.gz"

    # notify when the package is updated.
    maintainers("finsberg")

    # FIXME: Add the SPDX identifier of the project's license below.
    # See https://spdx.org/licenses/ for a list. Upon manually verifying
    # the license, set checked_by to your Github username.
    license("MIT", checked_by="finsberg")

    version("main", branch="main")
    version("1.2.3", sha256="65bed1747a9e47f59300d39336af2282bb6fe5a6dc6dd7a7038dd6ba06af7333")
    version("1.3.1", sha256="20e789041c185d34392e64b5e34365616f9b743cfcb56a4b66e0d9846377b23b")
    version("1.4.0", sha256="03c6ee49988e579682cbb4a8fcf7e9cfadd34f60598c871843cb334ffdad7dd1")
    version("2.1.0", sha256="722fa0d0e3ca05bd576b475e3a9cb74bea3d3ef76104810f7ab5a4bed6a23a4a")
    version("2.2.0", sha256="2c7f39f20c0d03a632e292ee63730892d99510a389a5df18ce7b4d9ad960e15a")
    version("2.2.1", sha256="0b4b0bdd5fdc9626c21b758d16ddb0b93122d467e159149649296fd92b3172d1")
    version("2.4.0", sha256="49468971c8b73b1fa38f52f38b509de0433b3eff989f5ee0f6356008b739fd43")
    version("2.4.1", sha256="af11651bdb30c768dda9190f617b717564e3a4638e9b73d03c3ffd0a9999a0a0")

    # Python version and Build backend
    depends_on("python@3.10:", type=("build", "run"))
    depends_on("python@3.11:", type=("build", "run"), when="@2.1:")
    depends_on("py-setuptools@61.2:", type="build")

    # Core dependencies
    depends_on("py-scipy", type=("build", "run"))
    depends_on("py-requests", type=("build", "run"), when="@1.4:")
    depends_on("py-meshio@2.3.5:", type=("build", "run"))
    depends_on("py-numpy", type=("build", "run"))
    depends_on("py-h5py+mpi", type=("build", "run"))
    depends_on("py-pyvista", type=("build", "run"))
    depends_on("py-gmsh@:4.13.1", type=("build", "run"))
    depends_on("gmsh@:4.13.1", type=("build", "run"))
    # OpenGL dependency for gmsh
    depends_on("mesa-glu", type=("build", "run"))
    # X11 library
    depends_on("libxcursor", type=("build", "run"))
    depends_on("libxft", type=("build", "run"))
    depends_on("libxrender", type=("build", "run"))
    depends_on("libxinerama", type=("build", "run"))
