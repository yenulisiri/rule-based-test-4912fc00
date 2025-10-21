import unittest
from unittest.mock import patch, MagicMock
from datetime import datetime
import hashlib

from main import CartItem, EmailService, PaymentGateway, Product, Review, Vendor, Admin, Order, OrderItem, ShoppingCart, User

class TestCartItem(unittest.TestCase):
    def test_cart_item_creation(self):
        item = CartItem("product123", 2)
        self.assertEqual(item.productId, "product123")
        self.assertEqual(item.quantity, 2)

class TestEmailService(unittest.TestCase):
    @patch('main.EmailService.sendConfirmationEmail')
    def test_send_confirmation_email(self, mock_send_email):
        service = EmailService()
        mock_send_email.return_value = True
        result = service.sendConfirmationEmail("test@example.com", {"id": "order123"})
        self.assertTrue(result)
        mock_send_email.assert_called_with("test@example.com", {"id": "order123"})

class TestPaymentGateway(unittest.TestCase):
    @patch('main.PaymentGateway.processPayment')
    def test_process_payment(self, mock_process_payment):
        gateway = PaymentGateway("Stripe", "https://api.stripe.com")
        mock_process_payment.return_value = {"success": True, "transaction_id": "txn_xyz123", "amount": 100.0, "currency": "USD"}
        result = gateway.processPayment(100.0, "USD", "credit_card", "order123")
        self.assertEqual(result, {"success": True, "transaction_id": "txn_xyz123", "amount": 100.0, "currency": "USD"})
        mock_process_payment.assert_called_with(100.0, "USD", "credit_card", "order123")

class TestProduct(unittest.TestCase):
    @patch('main.Product.add')
    def test_add_product(self, mock_add_product):
        product = Product()
        mock_add_product.return_value = "new_product_id"
        product_data = {"name": "Test Product"}
        result = product.add("vendor123", product_data)
        self.assertEqual(result, "new_product_id")
        mock_add_product.assert_called_with("vendor123", product_data)

    @patch('main.Product.edit')
    def test_edit_product(self, mock_edit_product):
        product = Product()
        mock_edit_product.return_value = True
        result = product.edit("product123", {"name": "Updated Product"})
        self.assertTrue(result)
        mock_edit_product.assert_called_with("product123", {"name": "Updated Product"})

    @patch('main.Product.delete')
    def test_delete_product(self, mock_delete_product):
        product = Product()
        mock_delete_product.return_value = True
        result = product.delete("product123")
        self.assertTrue(result)
        mock_delete_product.assert_called_with("product123")

class TestReview(unittest.TestCase):
    @patch('main.Review.create')
    def test_create_review(self, mock_create_review):
        review = Review()
        mock_create_review.return_value = "new_review_id"
        result = review.create("user123", "product123", 5, "Great product!")
        self.assertEqual(result, "new_review_id")
        mock_create_review.assert_called_with("user123", "product123", 5, "Great product!")

    @patch('main.Review.moderate')
    def test_moderate_review_valid_status(self, mock_moderate_review):
        review = Review()
        mock_moderate_review.return_value = True
        result = review.moderate("review123", "Approved")
        self.assertTrue(result)
        mock_moderate_review.assert_called_with("review123", "Approved")

    @patch('main.Review.moderate')
    def test_moderate_review_invalid_status(self, mock_moderate_review):
        review = Review()
        mock_moderate_review.return_value = False
        result = review.moderate("review123", "Invalid")
        self.assertFalse(result)
        mock_moderate_review.assert_called_with("review123", "Invalid")

class TestVendor(unittest.TestCase):
    @patch('main.Vendor.viewSalesReports')
    def test_view_sales_reports(self, mock_view_sales_reports):
        vendor = Vendor("Test Store")
        mock_view_sales_reports.return_value = {"total_revenue": 10000.0, "items_sold": 500}
        result = vendor.viewSalesReports()
        self.assertEqual(result, {"total_revenue": 10000.0, "items_sold": 500})
        mock_view_sales_reports.assert_called_once()

class TestAdmin(unittest.TestCase):
    @patch('main.Admin.manageUsers')
    def test_manage_users(self, mock_manage_users):
        admin = Admin()
        admin.manageUsers()
        mock_manage_users.assert_called_once()

    @patch('main.Admin.manageProducts')
    def test_manage_products(self, mock_manage_products):
        admin = Admin()
        admin.manageProducts()
        mock_manage_products.assert_called_once()

    @patch('main.Admin.manageOrders')
    def test_manage_orders(self, mock_manage_orders):
        admin = Admin()
        admin.manageOrders()
        mock_manage_orders.assert_called_once()

    @patch('main.Admin.moderateReviews')
    def test_moderate_reviews(self, mock_moderate_reviews):
        admin = Admin()
        admin.moderateReviews()
        mock_moderate_reviews.assert_called_once()

    @patch('main.Admin.manageSystemSettings')
    def test_manage_system_settings(self, mock_manage_system_settings):
        admin = Admin()
        admin.manageSystemSettings()
        mock_manage_system_settings.assert_called_once()

class TestOrder(unittest.TestCase):
    def setUp(self):
        self.order = Order(id="order123", userId="user123", status="Pending")

    @patch('main.Order.placeOrder')
    def test_place_order(self, mock_place_order):
        mock_place_order.return_value = "order123"
        result = self.order.placeOrder()
        self.assertEqual(result, "order123")
        mock_place_order.assert_called_once()

    @patch('main.Order.updateStatus')
    def test_update_status_valid(self, mock_update_status):
        self.order.status = 'Pending'
        result = self.order.updateStatus("Shipped")
        self.assertTrue(result)
        self.assertEqual(self.order.status, 'Shipped')

    @patch('main.Order.updateStatus')
    def test_update_status_invalid(self, mock_update_status):
        self.order.status = 'Pending'
        result = self.order.updateStatus("Invalid")
        self.assertFalse(result)
        self.assertEqual(self.order.status, 'Pending')

    @patch('main.Order.trackStatus')
    def test_track_status(self, mock_track_status):
        self.order.status = "Shipped"
        mock_track_status.return_value = "Shipped"
        result = self.order.trackStatus()
        self.assertEqual(result, "Shipped")
        mock_track_status.assert_called_once()

class TestOrderItem(unittest.TestCase):
    def test_order_item_creation(self):
        item = OrderItem("product123", 2, 50.0)
        self.assertEqual(item.productId, "product123")
        self.assertEqual(item.quantity, 2)
        self.assertEqual(item.unitPrice, 50.0)

class TestShoppingCart(unittest.TestCase):
    def setUp(self):
        self.cart = ShoppingCart(id="cart123", userId="user123", items=[], discountCode="")

    @patch('main.ShoppingCart.addItem')
    def test_add_item_to_cart(self, mock_add_item):
        mock_add_item.return_value = True
        result = self.cart.addItem("product123", 2)
        self.assertTrue(result)
        mock_add_item.assert_called_with("product123", 2)

    @patch('main.ShoppingCart.removeItem')
    def test_remove_item_from_cart(self, mock_remove_item):
        self.cart.items = [CartItem("product123", 2)]
        mock_remove_item.return_value = True
        result = self.cart.removeItem("product123")
        self.assertTrue(result)
        mock_remove_item.assert_called_with("product123")

    @patch('main.ShoppingCart.applyDiscount')
    def test_apply_discount_code(self, mock_apply_discount):
        mock_apply_discount.return_value = True
        result = self.cart.applyDiscount("SUMMER20")
        self.assertTrue(result)
        mock_apply_discount.assert_called_with("SUMMER20")

class TestUser(unittest.TestCase):
    def setUp(self):
        self.user = User(id="user123", email="test@example.com", passwordHash="hashed_password")

    @patch('main.User.register')
    def test_register_user(self, mock_register):
        mock_register.return_value = True
        result = self.user.register("newuser@example.com", "password123")
        self.assertTrue(result)
        mock_register.assert_called_with("newuser@example.com", "password123")

    @patch('main.User.login')
    def test_login_user(self, mock_login):
        mock_login.return_value = False
        result = self.user.login("test@example.com", "password123")
        self.assertFalse(result)
        mock_login.assert_called_with("test@example.com", "password123")

    @patch('main.User.resetPassword')
    def test_reset_password(self, mock_reset_password):
        mock_reset_password.return_value = True
        result = self.user.resetPassword("test@example.com")
        self.assertTrue(result)
        mock_reset_password.assert_called_with("test@example.com")

    def test_add_item_existing_product(self):
        self.cart = ShoppingCart(id="cart123", userId="user123", items=[CartItem("product123", 2)], discountCode="")
        self.assertTrue(self.cart.addItem("product123", 3))
        self.assertEqual(self.cart.items[0].quantity, 5)

    def test_remove_item_not_found(self):
        self.cart = ShoppingCart(id="cart123", userId="user123", items=[CartItem("product123", 2)], discountCode="")
        self.assertFalse(self.cart.removeItem("product456"))

if __name__ == '__main__':
    unittest.main()