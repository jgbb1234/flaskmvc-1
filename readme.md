[![Open in Gitpod](https://gitpod.io/button/open-in-gitpod.svg)](https://gitpod.io/#https://github.com/uwidcit/flaskmvc)
<a href="https://render.com/deploy?repo=https://github.com/uwidcit/flaskmvc">
  <img src="https://render.com/images/deploy-to-render-button.svg" alt="Deploy to Render">
</a>

![Tests](https://github.com/uwidcit/flaskmvc/actions/workflows/dev.yml/badge.svg)

# Flask MVC Template
A template for flask applications structured in the Model View Controller pattern [Demo](https://dcit-flaskmvc.herokuapp.com/). [Postman Collection](https://documenter.getpostman.com/view/583570/2s83zcTnEJ)


# Dependencies
* Python3/pip3
* Packages listed in requirements.txt

# Installing Dependencies
```bash
$ pip install -r requirements.txt
```

# Configuration Management


Configuration information such as the database url/port, credentials, API keys etc are to be supplied to the application. However, it is bad practice to stage production information in publicly visible repositories.
Instead, all config is provided by a config file or via [environment variables](https://linuxize.com/post/how-to-set-and-list-environment-variables-in-linux/).

## In Development

When running the project in a development environment (such as gitpod) the app is configured via default_config.py file in the App folder. By default, the config for development uses a sqlite database.

default_config.py
```python
SQLALCHEMY_DATABASE_URI = "sqlite:///temp-database.db"
SECRET_KEY = "secret key"
JWT_ACCESS_TOKEN_EXPIRES = 7
ENV = "DEVELOPMENT"
```

These values would be imported and added to the app in load_config() function in config.py

config.py
```python
# must be updated to inlude addtional secrets/ api keys & use a gitignored custom-config file instad
def load_config():
    config = {'ENV': os.environ.get('ENV', 'DEVELOPMENT')}
    delta = 7
    if config['ENV'] == "DEVELOPMENT":
        from .default_config import JWT_ACCESS_TOKEN_EXPIRES, SQLALCHEMY_DATABASE_URI, SECRET_KEY
        config['SQLALCHEMY_DATABASE_URI'] = SQLALCHEMY_DATABASE_URI
        config['SECRET_KEY'] = SECRET_KEY
        delta = JWT_ACCESS_TOKEN_EXPIRES
...
```

## In Production

When deploying your application to production/staging you must pass
in configuration information via environment tab of your render project's dashboard.

![perms](./images/fig1.png)

# Flask Commands

wsgi.py is a utility script for performing various tasks related to the project. You can use it to import and test any code in the project. 
You just need create a manager command function, for example:

```python
# inside wsgi.py

user_cli = AppGroup('user', help='User object commands')

@user_cli.cli.command("create-user")
@click.argument("username")
@click.argument("password")
def create_user_command(username, password):
    create_user(username, password)
    print(f'{username} created!')

app.cli.add_command(user_cli) # add the group to the cli

```

Then execute the command invoking with flask cli with command name and the relevant parameters

```bash
$ flask user create bob bobpass
```

## Available CLI Commands

This volunteer hour tracking system provides comprehensive CLI commands organized into groups:

### Database Management

```bash
# Initialize the database (must be run first)
$ python -m flask --app wsgi.py init
```

### User Management Commands

```bash
# Create a user with default credentials (rob/robpass)
$ python -m flask --app wsgi.py user create

# Create a user with specific credentials
$ python -m flask --app wsgi.py user create alice alicepass

# List all users in string format
$ python -m flask --app wsgi.py user list

# List all users in JSON format
$ python -m flask --app wsgi.py user list json
```

### Student Management Commands

```bash
# Create a new student
$ python -m flask --app wsgi.py student create S12345 "John Doe" "john@example.com"

# List all students with their hours
$ python -m flask --app wsgi.py student list

# Display student leaderboard ranked by volunteer hours
$ python -m flask --app wsgi.py student leaderboard

# View accolades/achievements for a specific student
$ python -m flask --app wsgi.py student accolades S12345

# Student requests hour confirmation from staff
$ python -m flask --app wsgi.py student request S12345 T001 5.5 "Tutoring math students"
```

### Staff Management Commands

```bash
# Create a new staff member
$ python -m flask --app wsgi.py staff create T001 "Ms. Smith" "smith@school.edu" "Mathematics"

# List all staff members
$ python -m flask --app wsgi.py staff list

# Staff directly logs hours for a student (auto-confirmed)
$ python -m flask --app wsgi.py staff log T001 S12345 3.0 "Leading study group"

# View pending hour confirmations for a staff member
$ python -m flask --app wsgi.py staff pending T001

# Confirm hours for a student (by log ID)
$ python -m flask --app wsgi.py staff confirm 1

# Reject hours for a student (by log ID)
$ python -m flask --app wsgi.py staff reject 2
```

### Hour Log Management Commands

```bash
# View all pending hour requests
$ python -m flask --app wsgi.py hours pending

# View all hour logs (all statuses)
$ python -m flask --app wsgi.py hours all

# View only confirmed hours
$ python -m flask --app wsgi.py hours all confirmed

# View only rejected hours
$ python -m flask --app wsgi.py hours all rejected

# View only pending hours
$ python -m flask --app wsgi.py hours all pending
```

### Testing Commands

```bash
# Run all user tests
$ python -m flask --app wsgi.py test user

# Run only unit tests
$ python -m flask --app wsgi.py test user unit

# Run only integration tests
$ python -m flask --app wsgi.py test user int
```

## Student Achievement System

Students automatically earn accolades based on their total volunteer hours:

- **Bronze Volunteer**: 10+ hours
- **Silver Volunteer**: 25+ hours  
- **Gold Volunteer**: 50+ hours

View student achievements with:
```bash
$ python -m flask --app wsgi.py student accolades [STUDENT_ID]
```

## Workflow Examples

### Complete Testing Workflow

```bash
# 1. Initialize database
$ python -m flask --app wsgi.py init

# 2. Create staff members
$ python -m flask --app wsgi.py staff create T001 "Ms. Johnson" "johnson@school.edu" "Science"
$ python -m flask --app wsgi.py staff create T002 "Mr. Brown" "brown@school.edu" "English"

# 3. Create students
$ python -m flask --app wsgi.py student create S001 "Alice Student" "alice@student.edu"
$ python -m flask --app wsgi.py student create S002 "Bob Student" "bob@student.edu"

# 4. Student requests hour confirmation
$ python -m flask --app wsgi.py student request S001 T001 8.0 "Science lab volunteer work"

# 5. Staff logs hours directly
$ python -m flask --app wsgi.py staff log T001 S002 6.5 "After-school tutoring"

# 6. Check pending requests
$ python -m flask --app wsgi.py hours pending

# 7. Staff confirms pending hours
$ python -m flask --app wsgi.py staff confirm 1

# 8. View leaderboard
$ python -m flask --app wsgi.py student leaderboard

# 9. Check student accolades
$ python -m flask --app wsgi.py student accolades S001
```


# Running the Project

_For development run the serve command (what you execute):_
```bash
$ flask run
```

_For production using gunicorn (what the production server executes):_
```bash
$ gunicorn wsgi:app
```

# Deploying
You can deploy your version of this app to render by clicking on the "Deploy to Render" link above.

# Initializing the Database
When connecting the project to a fresh empty database ensure the appropriate configuration is set then file then run the following command. This must also be executed once when running the app on heroku by opening the heroku console, executing bash and running the command in the dyno.

```bash
$ flask init
```

# Database Migrations
If changes to the models are made, the database must be'migrated' so that it can be synced with the new models.
Then execute following commands using manage.py. More info [here](https://flask-migrate.readthedocs.io/en/latest/)

```bash
$ flask db init
$ flask db migrate
$ flask db upgrade
$ flask db --help
```

# Testing

## Unit & Integration
Unit and Integration tests are created in the App/test. You can then create commands to run them. Look at the unit test command in wsgi.py for example

```python
@test.command("user", help="Run User tests")
@click.argument("type", default="all")
def user_tests_command(type):
    if type == "unit":
        sys.exit(pytest.main(["-k", "UserUnitTests"]))
    elif type == "int":
        sys.exit(pytest.main(["-k", "UserIntegrationTests"]))
    else:
        sys.exit(pytest.main(["-k", "User"]))
```

You can then execute all user tests as follows

```bash
$ flask test user
```

You can also supply "unit" or "int" at the end of the comand to execute only unit or integration tests.

You can run all application tests with the following command

```bash
$ pytest
```

## Test Coverage

You can generate a report on your test coverage via the following command

```bash
$ coverage report
```

You can also generate a detailed html report in a directory named htmlcov with the following comand

```bash
$ coverage html
```

# Troubleshooting

## Views 404ing

If your newly created views are returning 404 ensure that they are added to the list in main.py.

```python
from App.views import (
    user_views,
    index_views
)

# New views must be imported and added to this list
views = [
    user_views,
    index_views
]
```

## Cannot Update Workflow file

If you are running into errors in gitpod when updateding your github actions file, ensure your [github permissions](https://gitpod.io/integrations) in gitpod has workflow enabled ![perms](./images/gitperms.png)

## Database Issues

If you are adding models you may need to migrate the database with the commands given in the previous database migration section. Alternateively you can delete you database file.
