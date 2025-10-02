from setuptools import setup, find_packages

setup(
    name="simbirsoft-test-task",
    version="1.0.0",
    packages=find_packages(),
    install_requires=[
        "selenium>=4.15.0",
        "pytest>=7.4.3",
        "allure-pytest>=2.13.2",
        "webdriver-manager>=4.0.1",
        "pytest-html>=4.0.2",
        "faker>=19.6.2",
    ],
)