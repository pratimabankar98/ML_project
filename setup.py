# Setup script for the project creating ML app as a package and 
# install in project and deploy in pypi anyone can do installantion and use it
from setuptools import setup, find_packages
from typing import List

HYPHEN_E_DOT = '-e .'
def get_requirements(file_path:str)->List[str]:
    '''
    This function will return the list of requirements
    '''
    requirements = []
    with open(file_path) as file_obj: # Reading of requirements.txt file and storing in requirements list
        requirements = file_obj.readlines() # Readlines will read all the lines in the file and store it in requirements list
        requirements = [req.replace("\n","") for req in requirements]

        # Remove -e . from requirements if it is present (its is used to run setup.py file)
        # when requiremnest.txt is used for installation of package in project and deploy in pypi
        if HYPHEN_E_DOT in requirements:
            requirements.remove(HYPHEN_E_DOT)

    return requirements


setup(

    name='mlproject',
    version='0.0.1',
    author='Pratima',
    author_email="pratimabankar98.2022@gmail.com",
    packages=find_packages(),
    install_requires= get_requirements('requirements.txt'),
    
)