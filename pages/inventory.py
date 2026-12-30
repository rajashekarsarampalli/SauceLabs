from playwright.sync_api import Page

class InventoryPage:
    def __init__(self, page: Page):
        self.page = page

        self.products = self.page.locator(".inventory_item")
        self.cart_link = self.page.locator('[data-test="shopping-cart-link"]')
        self.cart_badge = self.page.locator('[data-test="shopping-cart-badge"]')
        self.dropdown = self.page.locator('[data-test="product-sort-container"]')

    def get_product(self, name: str):
        return self.products.filter(has_text=name)

    def add_to_cart(self, name: str):
        product = self.get_product(name)
        product.get_by_role("button", name="Add to cart").click()

    def remove_from_cart(self, name: str):
        product = self.get_product(name)
        product.get_by_role("button", name="Remove").click()

    def get_cart_badge_num(self) -> str:
        return self.cart_badge.inner_text()

    def sort_by(self,value: str):
        self.dropdown.select_option(value) 

    def get_all_product_names(self) -> list[str]:
        return self.page.locator('[data-test="inventory-item-name"]').all_inner_texts()

    def get_all_product_prices(self) -> list[float]:
        prices = self.page.locator('[data-test="inventory-item-price"]').all_inner_texts()
        return [float(p.replace("$","")) for p in prices]

    def open_product(self,name: str):
        self.get_product(name).locator('[data-test="inventory-item-name"]').click()

    def open_cart(self):
        self.cart_link.click()

    def open_menu(self):
        self.page.get_by_role("button",name="Open Menu").click()

    def logout(self):
        self.open_menu()
        self.page.locator('[data-test="logout-sidebar-link"]').cilck()

    def reset_app_state(self):
        self.open_menu()
        self.page.locator('[data-test="reset-sidebar-link"]').click()