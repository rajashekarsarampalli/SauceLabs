from playwright.sync_api import expect
import pytest

@pytest.mark.parametrize(
    "username",
    [
      "standard_user",
      "problem_user",
      "error_user",
      "performance_glitch_user"
    ]
)
def test_valid_user(login_page,username: str):
  login_page.login(username,"secret_sauce")
  expect(login_page.page).to_have_url("https://www.saucedemo.com/inventory.html")

@pytest.mark.parametrize(
    "username,password",
    [
      ("locked_out_user","secret_sauce"),
      ("",""),
      ("","secret_sauce"),
      ("standard_user",""),
      ("standard_user", "wrong_password"),
      ("invalid_user", "secret_sauce"),
    ]
)
def test_invalid_login(login_page, username: str, password: str):
  login_page.login(username,password)
  expect(login_page.page.locator('[data-test="error"]')).to_be_visible()



@pytest.mark.parametrize(
  "username,password,expected_error",
    [
        ("", "", "Epic sadface: Username is required"),
        ("", "secret_sauce", "Epic sadface: Username is required"),
        ("standard_user", "", "Epic sadface: Password is required"),
        ("locked_out_user", "secret_sauce", "Epic sadface: Sorry, this user has been locked out."),
        ("standard_user", "wrong_password", "Epic sadface: Username and password do not match any user in this service"),
        ("invalid_user", "secret_sauce", "Epic sadface: Username and password do not match any user in this service"),
    ],
)
def test_login_error_messages(login_page,username: str,password:str,expected_error: str):
  login_page.login(username,password)
  expect(login_page.error_message).to_contain_text(expected_error)



@pytest.mark.parametrize(
    "username,password",
    [
      ("locked_out_user","secret_sauce"),
      ("",""),
      ("","secret_sauce"),
      ("standard_user",""),
      ("standard_user", "wrong_password"),
      ("invalid_user", "secret_sauce"),
    ]
)
def test_dismiss_login_error_banner(login_page,username,password):
  login_page.login(username,password)
  expect(login_page.error_message).to_be_visible()
  login_page.error_button.click()
  expect(login_page.error_message).to_be_hidden()
  
def test_login_with_enter(login_page):
  login_page.username.fill("standard_user")
  login_page.password.fill("secret_sauce")
  login_page.password.press("Enter")
  expect(login_page.page).to_have_url(
    "https://www.saucedemo.com/inventory.html"
  )

def test_case_sensitivity(login_page):
  login_page.login("STANDARD_User","SECret_SAUce")
  expect(login_page.error_message).to_contain_text(
    "Epic sadface: Username and password do not match any user in this service"
  )
  expect(login_page.page).to_have_url("https://www.saucedemo.com/")

def test_with_trail_space(login_page):
  login_page.login("   standard_user","secret_sauce")
  expect(login_page.error_message).to_contain_text(
    "Epic sadface: Username and password do not match any user in this service"
  )
  expect(login_page.page).to_have_url("https://www.saucedemo.com/")

def test_password_masking(login_page):
  expect(login_page.password).to_have_attribute("type","password")

def test_access_without_logging(login_page):
  login_page.page.goto("https://www.saucedemo.com/inventory.html")
  expect(login_page.page).to_have_url(
    "https://www.saucedemo.com/"
  )

def test_session_persistance(login_page):
  login_page.login("standard_user","secret_sauce")
  expect(login_page.page).to_have_url(
  "https://www.saucedemo.com/inventory.html"
    )
  login_page.page.reload()
  expect(login_page.page).to_have_url(
"https://www.saucedemo.com/inventory.html"
  )

def test_with_back(login_page):
  login_page.login("standard_user","secret_sauce")
  expect(login_page.page).to_have_url(
    "https://www.saucedemo.com/inventory.html"
  )
  login_page.page.goto("https://www.saucedemo.com")
  login_page.page.go_back()
  expect(login_page.page).to_have_url(
    "https://www.saucedemo.com/inventory.html"
  )

def test_cookie_cleared_on_logout(login_page):
  login_page.login("standard_user","secret_sauce")

  cookies = login_page.page.context.cookies()

  assert any(
    cookie["name"] == "session-username"
    for cookie in cookies
  )

  login_page.page.get_by_role("button",name="Open Menu").click()
  login_page.page.get_by_text("Logout", exact=True).click()

  cookies = login_page.page.context.cookies()

  assert not any(
    cookie["name"] == "session-username"
    for cookie in cookies
  )
