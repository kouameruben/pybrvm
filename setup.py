from setuptools import setup, find_packages

with open("README.md", encoding="utf-8") as f:
    long_description = f.read()

setup(
    name="pybrvm",
    version="0.1.0",
    author="Kouame Ruben",
    author_email="kouameruben@gmail.com",
    description="Python package for BRVM (West African stock exchange) data",
    long_description=long_description,
    long_description_content_type="text/markdown",
    url="https://github.com/kouameruben/pybrvm",
    packages=find_packages(),
    python_requires=">=3.8",
    install_requires=[
        "pandas>=2.0",
        "numpy>=1.24",
        "requests>=2.31",
        "beautifulsoup4>=4.12",
    ],
    extras_require={
        "dev": ["pytest>=7.0"],
    },
    classifiers=[
        "Programming Language :: Python :: 3",
        "License :: OSI Approved :: MIT License",
        "Operating System :: OS Independent",
        "Topic :: Office/Business :: Financial :: Investment",
        "Intended Audience :: Financial and Insurance Industry",
        "Development Status :: 3 - Alpha",
    ],
    keywords="brvm stock market uemoa west africa bourse finance",
)
