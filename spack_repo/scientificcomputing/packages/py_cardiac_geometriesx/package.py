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
#     spack install py-cardiac-geometriesx
#
# You can edit this file again by typing:
#
#     spack edit py-cardiac-geometriesx
#
# See the Spack documentation for more information on packaging.
# ----------------------------------------------------------------------------

from spack_repo.builtin.build_systems.python import PythonPackage

from spack.package import *


class PyCardiacGeometriesx(PythonPackage):
    """Cardiac geometries for FEniCS."""

    homepage = "https://computationalphysiology.github.io/cardiac-geometriesx"
    git = "https://github.com/ComputationalPhysiology/cardiac-geometriesx.git"
    url = "https://github.com/ComputationalPhysiology/cardiac-geometriesx/archive/refs/tags/v0.12.0.tar.gz"

    # notify when the package is updated.
    maintainers("finsberg")

    # FIXME: Add the SPDX identifier of the project's license below.
    # See https://spdx.org/licenses/ for a list. Upon manually verifying
    # the license, set checked_by to your Github username.
    license("MIT", checked_by="finsberg")

    version("main", branch="main")
    version("0.12.0", sha256="93698a5d0d8ac7751c458dde963116a9c050c6d534b45cd034aa13dd668cc904")
    version("0.14.0", sha256="894dbfd847a6f528fbf967c085720a930c5f7b879adf84339f96c7880632e88b")
    version("0.15.1", sha256="cb2523900e79a388344e08c2f720f80aeaa489cbb9fa02a382919bf909c608df")
    version("0.16.0", sha256="51a80a5434b49e865ee25d19febf5d60a7adaa12f4d1fd6a6ca186b8239ad90c")
    version("0.17.0", sha256="435928cb5114d56c94439d2176d051a2de51b9bd4094506efb2b0879ceb27eb6")
    version("0.18.0", sha256="7e78dbb3c10ddc58768a5ad8a3bcd0d846c2d27e8059e96784fc45b1b58e4527")
    version("0.23.0", sha256="60124daadd1e63cc27e46a24241e7094917ca995fd15fe55828b65afa30472c2")
    version("0.23.1", sha256="d49281d123d5809b40d1a8cc04d849f7b8254a5c9829352c44beb67714b4c4f0")
    version("0.24.0", sha256="a6dc3d213c3199ff7f13d8e163b982ef66e44fd099af594b23150d33f46d68f8")
    version("0.28.0", sha256="a160efdfabb06b82a56ceb081607cd185a94323cbffbbdf42bada6e0aef9bbe9")
    version("0.28.2", sha256="a5ea235bdf178394be7f543f25dad3e239e9fdd7787c98a271b307bf370062cd")

    # Python version and Build backend
    depends_on("python@3.10:", type=("build", "run"))
    depends_on("py-setuptools@61.2:", type="build")

    variant("ukb", default=True, description="Add ukb-atla")
    variant("ldrb", default=True, description="Add fenicsx-ldrb")

    # Core dependencies
    depends_on("py-fenics-dolfinx+petsc4py", type=("build", "run"))
    depends_on("py-fenics-dolfinx@0.10:", type=("build", "run"), when="@0.17:")
    depends_on("py-rich-click", type=("build", "run"))
    depends_on("py-cardiac-geometries-core", type=("build", "run"))
    depends_on("py-cardiac-geometries-core@1.6:", type=("build", "run"), when="@0.17:")
    depends_on("py-structlog", type=("build", "run"))

    depends_on("py-io4dolfinx+adios2+xdmf", type=("build", "run"), when="@0.13.0:")
    depends_on("py-adios4dolfinx", type=("build", "run"), when="@:0.12.0")

    depends_on("py-scifem", type=("build", "run"))
    depends_on("py-fenicsx-compat@0.4:", when="@0.17:", type=("build", "run"))

    with when("+ukb"):
        depends_on("py-ukb-atlas", type=("build", "run"))
        depends_on("py-ukb-atlas@2.1.0:", type=("build", "run"), when="@0.17:")

    with when("+ldrb"):
        depends_on("py-fenicsx-ldrb", type=("build", "run"))
        depends_on("py-fenicsx-ldrb@0.2.0:", type=("build", "run"), when="@0.17:")
