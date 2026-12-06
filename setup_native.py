# free signals: https://194-242-56-10.sslip.io/m/gh
from pybind11.setup_helpers import Pybind11Extension, build_ext
from setuptools import setup

ext_modules = [
    Pybind11Extension(
        "monte_neo.core.native_metrics",
        ["src/monte_neo/core/native/bindings.cpp"],
    ),
]

setup(
    name="monte-neo-native",
    ext_modules=ext_modules,
    cmdclass={"build_ext": build_ext},
)
