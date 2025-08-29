from setuptools import setup, find_packages

setup(
    name="gestor",
    version="0.1.0",
    packages=find_packages(),
    entry_points={
        "console_scripts": [
            "gestor=gestor.cli:main",
        ],
    },
    python_requires=">=3.8",
    description="Gestor de contraseñas simple desde CLI",
    long_description=open("README.md").read(),
    long_description_content_type="text/markdown",
    author="Victor17v",
    license="MIT",
)
