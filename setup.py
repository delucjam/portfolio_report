#setup.py

from setuptools import setup, find_packages

setup(
    name="portfolio_report_delucjam",
    version="1.0.0",
    packages=find_packages(),
    install_requires=[
        "requests==2.34.2", "requests-mock==1.12.1", "alpha_vantage==3.0.0", "pytest==9.2.0"
    ],
)