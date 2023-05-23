cd Team3\DRF-team3
pip install virtualenv
 open folder virtualenv --> virtualenv -p python3 venv--> venv\scripts\activate.bat
(venv)--->pip install djangorestframework django
(venv)pip install -r requirements.txt


----------------------------------------------------------

# Create the project directory
mkdir tutorial
cd tutorial

# Create a virtual environment to isolate our package dependencies locally
python3 -m venv env
source env/bin/activate  # On Windows use `env\Scripts\activate`

# Install Django and Django REST framework into the virtual environment
pip install django
pip install djangorestframework
(venv)--->pip install djangorestframework django
(venv)pip install -r requirements.txt