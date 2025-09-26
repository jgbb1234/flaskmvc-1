import click, pytest, sys
from flask import Flask
from flask.cli import with_appcontext, AppGroup

from App.database import db, get_migrate
from App.models import User
from App.main import create_app
from App.controllers import ( 
    create_user, get_all_users_json, get_all_users, initialize,
    create_student, get_all_students, get_student_by_id, get_student_leaderboard, get_student_accolades,
    create_staff, get_all_staff, get_staff_by_id, log_student_hours, get_pending_confirmations,
    request_hour_confirmation, confirm_hours, reject_hours, get_pending_requests, get_all_hour_logs
)


# This commands file allow you to create convenient CLI commands for testing controllers

app = create_app()
migrate = get_migrate(app)

# This command creates and initializes the database
@app.cli.command("init", help="Creates and initializes the database")
def init():
    initialize()
    print('database intialized')

'''
User Commands
'''

# Commands can be organized using groups

# create a group, it would be the first argument of the comand
# eg : flask user <command>
user_cli = AppGroup('user', help='User object commands') 

# Then define the command and any parameters and annotate it with the group (@)
@user_cli.command("create", help="Creates a user")
@click.argument("username", default="rob")
@click.argument("password", default="robpass")
def create_user_command(username, password):
    create_user(username, password)
    print(f'{username} created!')

# this command will be : flask user create bob bobpass

@user_cli.command("list", help="Lists users in the database")
@click.argument("format", default="string")
def list_user_command(format):
    if format == 'string':
        print(get_all_users())
    else:
        print(get_all_users_json())

app.cli.add_command(user_cli) # add the group to the cli

'''
Student Commands
'''
student_cli = AppGroup('student', help='Student management commands')

@student_cli.command("create", help="Creates a student")
@click.argument("student_id")
@click.argument("name")
@click.argument("email")
def create_student_command(student_id, name, email):
    student = create_student(student_id, name, email)
    if student:
        print(f'Student {name} ({student_id}) created!')
    else:
        print(f'Student with ID {student_id} already exists!')

@student_cli.command("list", help="Lists all students")
def list_students_command():
    students = get_all_students()
    if students:
        print("\nAll Students:")
        for student in students:
            print(f"ID: {student.student_id}, Name: {student.name}, Hours: {student.total_hours}")
    else:
        print("No students found.")

@student_cli.command("leaderboard", help="Shows student leaderboard by hours")
def leaderboard_command():
    students = get_student_leaderboard()
    if students:
        print("\n=== STUDENT LEADERBOARD ===")
        for i, student in enumerate(students, 1):
            print(f"{i}. {student.name} ({student.student_id}) - {student.total_hours} hours")
    else:
        print("No students found.")

@student_cli.command("accolades", help="Shows accolades for a student")
@click.argument("student_id")
def accolades_command(student_id):
    accolades = get_student_accolades(student_id)
    if accolades is None:
        print(f"Student {student_id} not found!")
        return
    
    student = get_student_by_id(student_id)
    print(f"\n=== ACCOLADES FOR {student.name} ===")
    print(f"Total Hours: {student.total_hours}")
    if accolades:
        for accolade in accolades:
            print(f"🏆 {accolade}")
    else:
        print("No accolades yet. Keep volunteering!")

@student_cli.command("request", help="Request hour confirmation")
@click.argument("student_id")
@click.argument("staff_id")
@click.argument("hours", type=float)
@click.argument("description")
def request_hours_command(student_id, staff_id, hours, description):
    log = request_hour_confirmation(student_id, staff_id, hours, description)
    if log:
        print(f'Hour confirmation request submitted! (Log ID: {log.id})')
    else:
        print('Error: Student or Staff not found!')

app.cli.add_command(student_cli)

'''
Staff Commands
'''
staff_cli = AppGroup('staff', help='Staff management commands')

@staff_cli.command("create", help="Creates a staff member")
@click.argument("staff_id")
@click.argument("name")
@click.argument("email")
@click.argument("department")
def create_staff_command(staff_id, name, email, department):
    staff = create_staff(staff_id, name, email, department)
    if staff:
        print(f'Staff {name} ({staff_id}) created!')
    else:
        print(f'Staff with ID {staff_id} already exists!')

@staff_cli.command("list", help="Lists all staff")
def list_staff_command():
    staff = get_all_staff()
    if staff:
        print("\nAll Staff:")
        for s in staff:
            print(f"ID: {s.staff_id}, Name: {s.name}, Department: {s.department}")
    else:
        print("No staff found.")

@staff_cli.command("log", help="Log hours for a student")
@click.argument("staff_id")
@click.argument("student_id")
@click.argument("hours", type=float)
@click.argument("description")
def log_hours_command(staff_id, student_id, hours, description):
    log = log_student_hours(staff_id, student_id, hours, description)
    if log:
        print(f'Hours logged for student {student_id}! (Log ID: {log.id})')
        # Auto-confirm since staff is logging directly
        confirm_hours(log.id)
        print('Hours automatically confirmed!')
    else:
        print('Error: Student or Staff not found!')

@staff_cli.command("pending", help="View pending hour confirmations")
@click.argument("staff_id")
def pending_confirmations_command(staff_id):
    logs = get_pending_confirmations(staff_id)
    if logs:
        print(f"\nPending confirmations for staff {staff_id}:")
        for log in logs:
            print(f"Log ID: {log.id}, Student: {log.student.name}, Hours: {log.hours}, Description: {log.description}")
    else:
        print("No pending confirmations.")

@staff_cli.command("confirm", help="Confirm hours for a student")
@click.argument("log_id", type=int)
def confirm_hours_command(log_id):
    if confirm_hours(log_id):
        print(f'Hours confirmed for log {log_id}!')
    else:
        print(f'Error confirming hours for log {log_id}!')

@staff_cli.command("reject", help="Reject hours for a student")
@click.argument("log_id", type=int)
def reject_hours_command(log_id):
    if reject_hours(log_id):
        print(f'Hours rejected for log {log_id}!')
    else:
        print(f'Error rejecting hours for log {log_id}!')

app.cli.add_command(staff_cli)

'''
Hours Commands
'''
hours_cli = AppGroup('hours', help='Hour log management commands')

@hours_cli.command("pending", help="View all pending hour requests")
def pending_hours_command():
    logs = get_pending_requests()
    if logs:
        print("\nAll Pending Hour Requests:")
        for log in logs:
            print(f"Log ID: {log.id}, Student: {log.student.name} ({log.student.student_id}), Staff: {log.staff.name}, Hours: {log.hours}")
            print(f"  Description: {log.description}")
            print(f"  Date: {log.date_logged}")
            print()
    else:
        print("No pending hour requests.")

@hours_cli.command("all", help="View all hour logs")
@click.argument("status", default="all")
def all_hours_command(status):
    logs = get_all_hour_logs()
    if status != "all":
        logs = [log for log in logs if log.status == status]
    
    if logs:
        print(f"\nHour Logs ({status}):")
        for log in logs:
            print(f"Log ID: {log.id}, Student: {log.student.name}, Hours: {log.hours}, Status: {log.status}")
    else:
        print(f"No hour logs found with status: {status}")

app.cli.add_command(hours_cli)

'''
Test Commands
'''

test = AppGroup('test', help='Testing commands') 

@test.command("user", help="Run User tests")
@click.argument("type", default="all")
def user_tests_command(type):
    if type == "unit":
        sys.exit(pytest.main(["-k", "UserUnitTests"]))
    elif type == "int":
        sys.exit(pytest.main(["-k", "UserIntegrationTests"]))
    else:
        sys.exit(pytest.main(["-k", "App"]))
    

app.cli.add_command(test)