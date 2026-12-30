from playwright import Page

class CartPage:
  def __init__(self,page: Page):
    self.page = page

    self.cart_items = self.page.locator(".cart_item")
    self.continue_shopping =  self.page.locator("[data-test='continue-shopping']")
    self.checkout = self.page.locator("[data-test='checkout']")
    self.cart_badge = self.page.locator("[data-test='shopping-cart-badge']")
    

  def get_item(self,name: str):
    return self.cart_items.filter(has_text=name)

  def get_item_names(self) -> list[str]:
    return self.cart_items.locator('[data-test="inventory-item-name"]').all_inner_texts()

  def get_item_prices(self) -> list[float]:
    prices = self.cart_items.locator('[data-test="inventory-item-price"]').all_inner_texts()
    return [float(p.replace("$","")) for p in prices]

  def open_item(self,name: str):
    self.get_item(name).locator('[data-test="inventory-item-name"]').click()

  def remove_item(self,name: str):
    self.get_item(name).get_by_role("button", name="Remove").click()

  def back_to_shopping(self):
    self.continue_shopping.click()

  def go_to_checkout(self):
    self.checkout.click()

  
  