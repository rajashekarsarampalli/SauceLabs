import pytest
from playwright.sync_api import Page
from pages.users import Auth
from pages.inventory import InventoryPage,open_cart
from pages.cart import CartPage

@pytest.fixture
def login_page(page: Page):
  page.goto("https://www.saucedemo.com/")
  obj = Auth(page)
  return obj

@pytest.fixture
def inventory_page(login_page: Auth):
  login_page.login("standard_user","secret_sauce")
  return InventoryPage(login_page.page)


@pytest.fixture
def cart_page(inventory_page: InventoryPage):
  inventory_page.open_cart()
  return CartPage(inventory_page.page)


  