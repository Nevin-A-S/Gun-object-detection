import setuptools
import setuptools.installer

with open("requirements.txt", "r") as f:
    requirements = f.read().splitlines()

setuptools.setup(
    name="Gun Detection MLOps",
    version="0.0.1",
    author="Nevin A S",
    author_email="nevinajithkumar@gmail.com",
    description="A MLOps project for Gun Detection",
    packages=setuptools.find_packages(),
    install_requires=requirements
    )