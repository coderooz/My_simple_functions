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
    install_requires=['time', 'json', 'os', 'pytz', 're','requests', 'datetime','json', 'csv', 'sqlite3', 'pandas', 'json',' mysql-connector-python', 'openpyxl','PyPDF2'],
    keywords=['python', 'file', 'fileHandleing', 'requests', 'requestsHandling', 'sqlite', 'sqlDbHandling', 'mysql'],
    classifiers=[
        "Development Status :: 1 - Planning",
        "Intended Audience :: Developers",
        "Programming Language :: Python :: 3",
        "Operating System :: Unix",
        "Operating System :: MacOS :: MacOS X",
        "Operating System :: Microsoft :: Windows",
    ]
    ext_modules=cythonize(["DataHandler.pyx", "DbHandler.pyx", ""])
)