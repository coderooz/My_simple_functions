from setuptools import setup, find_packages
import codecs
import os

here = os.path.abspath(os.path.dirname(__file__))

with codecs.open(os.path.join(here, "README.md"), encoding="utf-8") as fh:
    long_description = "\n" + fh.read()

VERSION = '0.0.1'
DESCRIPTION = 'Pre-made Python functions.'
LONG_DESCRIPTION = 'A package that allows to build other projects faster and more effectively. This package is made for preventing repetatively writing simple codes and to reduce unnecessary the possibility of a bug appearing in the code while reducing the production time required.'

# Setting up
setup(
    name="custom_functions",
    version=VERSION,
    author="Coderooz (Ranit Saha)",
    author_email="<viewersweb02@gmail.com>",
    description=DESCRIPTION,
    long_description_content_type="text/markdown",
    long_description=long_description,
    packages=find_packages(),
    znstall_requires=['pytz>=2023.3.0','requests>=2.31.0', 'db-sqlite3>=0.0.1', 'pandas>=2.1.3',' mysql-connector-python>=2.2.9', 'openpyxl>=3.1.2','PyPDF2>=3.0.0'],
    keywords=['python', 'file', 'fileHandleing', 'requests', 'requestsHandling', 'sqlite', 'sqlDbHandling', 'mysql'],
    classifiers=["License :: OSI Approved :: MIT Licence","Development Status :: 1 - Planning","Intended Audience :: Developers",
                 "Programming Language :: Python :: 3","Operating System :: Unix","Operating System :: MacOS :: MacOS X","Operating System :: Microsoft :: Windows"],
    licence = "MIT",
    extras_require={"dev": ["pytest>=7.0",  "twine>=4.0.2"]},
    python_requires=">=3.12.0"
)