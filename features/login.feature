Feature: Hudl Login
  As a registered Hudl user
  I want to log in to my account
  So that I can access my dashboard and manage my team videos

Scenario: Invalid email
    Given the user is on the Hudl login page
    When the user provides email "invalid.com"
    And the user clicks continue
    Then an email error message is displayed

Scenario: Invalid password
    Given the user is on the Hudl login page
    When the user attempts login with valid email and wrong password
    Then a login error message is displayed

  Scenario: Login with valid credentials
    Given the user is on the Hudl login page
    When the user logs in with valid credentials
    Then the hudl dashboard is displayed
