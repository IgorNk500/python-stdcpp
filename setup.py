"""Build Cython extensions"""
import os, sys
#from pathlib import Path
from os.path import join

from setuptools import setup, Extension, find_packages
from Cython.Build import cythonize

##### CONFIG #####

CYTHON_LANGUAGE_LEVEL = 3
CYTHON_LANGUAGE       = "c++"

##################


##### ARGUMENTS #####

# For macOS
if sys.platform == "darwin":
    # Compilator version for better support
    os.environ.setdefault("MACOSX_DEPLOYMENT_TARGET", "10.14")

# Compile arguments for better support and optimization
if os.name == 'nt':  # Windows (MSVC)
    CYTHON_COMPILE_ARGS = ['/std:c++17', '/EHsc', '/MD']
else:  # Linux / macOS (GCC / Clang)
    CYTHON_COMPILE_ARGS = ['-std=c++17']

#####################


extensions = [
'''
    Extension(
        "",
        sources=[join("", "")],
        extra_compile_args=CYTHON_COMPILE_ARGS,
        language=CYTHON_LANGUAGE
    )
'''
]

setup(
    packages=find_packages(),
    ext_modules=cythonize(extensions,
                          compiler_directives={'language_level': CYTHON_LANGUAGE_LEVEL}
                         )
)