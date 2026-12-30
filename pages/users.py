from playwright.sync_api import Page
class Auth:

  def __init__(self,page: Page):
    self.page = page

    self.username = self.page.locator("#user-name")
    self.password = self.page.locator("#password")
    self.button =  self.page.locator("#login-button")
    self.error_message = self.page.locator("[data-test='error']")
    self.error_button = self.page.locator("[data-test='error-button']")
    
  def login(self,username,password):
    self.username.fill(username)
    self.password.fill(password)
    self.button.click()




  