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
#     spack install py-cardiac-geometries-core
#
# You can edit this file again by typing:
#
#     spack edit py-cardiac-geometries-core
#
# See the Spack documentation for more information on packaging.
# ----------------------------------------------------------------------------

from spack_repo.builtin.build_systems.python import PythonPackage

from spack.package import *


class PyCardiacGeometriesCore(PythonPackage):
    """Core utilities for cardiac geometries, including mesh generation and IO."""

    homepage = "https://computationalphysiology.github.io/cardiac-geometries-core"
    git = "https://github.com/ComputationalPhysiology/cardiac-geometries-core.git"
    url = "https://github.com/ComputationalPhysiology/cardiac-geometries-core/archive/refs/tags/v1.2.2.tar.gz"

    # notify when the package is updated.
    maintainers("finsberg")

    # FIXME: Add the SPDX identifier of the project's license below.
    # See https://spdx.org/licenses/ for a list. Upon manually verifying
    # the license, set checked_by to your Github username.
    license("MIT", checked_by="finsberg")

    version("main", branch="main")
    version("1.2.2", sha256="bb7a003474d2f2013dcb2190ca1d30527f1e7aee3626114083f0656dc3830b9d")
    version("1.4.0", sha256="69b49e27c91e87e3c2b548a6a7a395cce7fe6091e7baec57f97a73f93cdc1178")
    version("1.5.0", sha256="330b26a6285b8e00739dcf52d9fac57480a8dbd3d120018c3f8f59666bb5de0d")
    version("1.6.0", sha256="32c67accda0378646c070f8e408a84411e500b6cf192bb54ae9c9f5a758118cd")
    version("1.7.0", sha256="07c9ada0eba56e872eb7850b351ba7fe587c91f5eea257239b5c519ba43e07d7")
    version("2.3.0", sha256="d7f8c94fdb82c5d38ba981331d5848bc268625ffc77c88daaefee70f77a5affc")
    version("2.3.1", sha256="d5e4932299a24e6ad2e8598151315d3a4aaef65ef202e1664c7ffff02ef78954")

    # Python version and Build backend
    depends_on("python@3.8:", type=("build", "run"))
    depends_on("py-setuptools@61.2:", type="build")

    # Core dependencies
    depends_on("py-rich-click", type=("build", "run"))
    depends_on("py-numpy", type=("build", "run"))
    depends_on("py-gmsh@:4.13.1", type=("build", "run"))
    depends_on("gmsh@:4.13.1", type=("build", "run"))
    # OpenGL dependency for gmsh
    depends_on("mesa-glu", type=("build", "run"))
    # X11 library
    depends_on("libxcursor", type=("build", "run"))
    depends_on("libxft", type=("build", "run"))
    depends_on("libxrender", type=("build", "run"))
    depends_on("libxinerama", type=("build", "run"))
