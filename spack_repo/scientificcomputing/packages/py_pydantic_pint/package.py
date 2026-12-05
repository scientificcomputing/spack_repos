# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)

from spack_repo.builtin.build_systems.python import PythonPackage

from spack.package import *


class PyPydanticPint(PythonPackage):
    """Pydantic validation for Pint Quantities."""

    homepage = "https://github.com/tylerh111/pydantic-pint"
    pypi = "pydantic-pint/pydantic_pint-0.7.0.tar.gz"

    maintainers("finsberg")

    license("MIT", checked_by="finsberg")

    version("0.7.0", sha256="3eee0678eede1c5c80de740392999b1f4cce1f48a09c70305cc969d40dd0d579")

    depends_on("python@3.8:", type=("build", "run"))

    depends_on("py-setuptools", type="build")
    depends_on("py-setuptools-scm", type="build")

    depends_on("py-pint@0.20:", type=("build", "run"))
    depends_on("py-pydantic@2:", type=("build", "run"))
