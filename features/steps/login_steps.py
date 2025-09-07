import os
from dotenv import load_dotenv
from behave import given, when, then
from pages.login_page import LoginPage

load_dotenv(dotenv_path=os.path.join(os.path.dirname(__file__), '..', '.env'))

@given("the user is on the Hudl login page")
def step_impl(context):
    context.login_page = LoginPage(context.page)
    context.login_page.navigate("https://www.hudl.com/login")

@when('the user provides email "{email}"')
def step_impl(context, email):
    context.login_page.enter_email(email)

@when("the user clicks continue")
def step_impl(context):
    context.login_page.click_continue()

@when('the user provides password "{password}"')
def step_impl(context, password):
    context.login_page.enter_password(password)

@when("the user clicks login")
def step_impl(context):
    context.login_page.click_login()

@when("the user attempts login with valid email and wrong password")
def step_impl(context):
    username = os.getenv("HUDL_USERNAME")
    wrong_password = "wrongpass"
    assert username, "Set HUDL_USERNAME in .env"
    context.login_page.login(username, wrong_password)

@when("the user logs in with valid credentials")
def step_impl(context):
    username = os.getenv("HUDL_USERNAME")
    password = os.getenv("HUDL_PASSWORD")
    assert username and password, "Set HUDL_USERNAME and HUDL_PASSWORD in features/.env"
    context.login_page.enter_email(username)
    context.login_page.click_continue()
    context.login_page.enter_password(password)
    context.login_page.click_login()

@then('an email error message is displayed')
def step_impl(context):
    error_text = context.login_page.get_email_error()
    assert error_text, "Expected an email error message but none found"

@then("a login error message is displayed")
def step_impl(context):
    error_text = context.login_page.get_login_error()
    assert "Your email or password is incorrect. Try again." in error_text

@then("the hudl dashboard is displayed")
def step_impl(context):
    context.page.wait_for_url("https://www.hudl.com/home")
    assert context.page.url == "https://www.hudl.com/home"