<div align="center">
	<!--Project logo-->
	<!--
	<img src="logo.png" alt="Logo">-->
	<!--<br/>-->
	<!--<br/>-->
	<a href="https://github.com/IgorNk500/python-stdcpp/actions/workflows/release_build.yml"><img src="https://github.com/IgorNk500/python-stdcpp/actions/workflows/release_build.yml/badge.svg" alt="Build"></a>
	<a href="https://github.com/IgorNk500/python-stdcpp/actions/workflows/pylint.yml"><img src="https://github.com/IgorNk500/python-stdcpp/actions/workflows/pylint.yml/badge.svg" alt="PyLint lint"></a>
        <br/>
        <a href="https://www.python.org/downloads/"><img src="https://img.shields.io/pypi/pyversions/stdc" alt="Supported Python versions"></a>
        <a href="https://github.com/IgorNk500/python-stdcpp"><img src="https://img.shields.io/badge/github-repo-blue?logo=github" alt="GitHub repository"></a>
</div>

***

# StdC
### STL C standard library bindings for Python
###### *[(Go to changelog)](CHANGELOG.md)*

## Table of contents
1. [Installing](#installing)
2. [Usage](#usage)
3. [Build](#build)
4. [Workflows](#workflows)

## Installing
```bash
python -m pip install stdcpp
```

## Usage



## Build
### To build the package, run:
```bash
python -m pip install build
python -m build .
```
Don't forget to change the config in the `pyproject.toml` file before doing this.\
**All distributions are stored in the `dist` folder**

## Workflows
**This project contains one workflow that:**
+ compiles Cython extentions,
+ builds sdist,
+ collects the wheel library,
+ adds it to the release files,
+ and uploads the release to PyPi.

**Also, project contains pylint workflow for code lint**

## If you encounter any errors, please open [issue](https://github.com/IgorNk500/python-stdcpp/issues/new "New issue") on GitHub.
