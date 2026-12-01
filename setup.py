from Cython.Build import cythonize
from setuptools import setup

setup(name="art-finder", ext_modules=cythonize("art_finder_C.pyx"))
