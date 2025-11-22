from setuptools import setup, find_packages

setup(
    name='mypackage',
    version='0.1',
    packages=find_packages(exclude=['tests*']),
    license='ALX_DATA',
    description='EDSA example python package',
    long_description=open('README.md').read(),
    install_requires=['numpy'],
    url='https://github.com/ExploHealth/mypackage',
    author='okeke chukwuebuka',
    author_email='okekeebuka27@gmail.com'
)