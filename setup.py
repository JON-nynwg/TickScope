from setuptools import setup, find_packages

setup(
    name="tickscope",
    version="0.1.0",
    description="Debugging framework for distributed time-sensitive applications (Cozaik/TTPython)",
    long_description=open("README.md", encoding="utf-8").read(),
    long_description_content_type="text/markdown",
    license="MIT",
    packages=find_packages(exclude=["tests", "tests.*"]),
    python_requires=">=3.8",
    install_requires=["pyyaml>=5.1"],
    entry_points={
        "console_scripts": [
            "tickscope=ttpython_debugger.cli.__main__:main",
        ],
    },
)
