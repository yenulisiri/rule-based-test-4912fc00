# Rule-Based Python Project

Pure rule-based Python project with comprehensive testing.

## Description
Rule-based testing: [
  {
    "functional_requirements": [
      "Users must be able to register and log in using email/password (FR-01).",
      "The system must support OAuth-based login (Google, Facebook, etc.) (FR-02).",
      "Users should be able to reset their password (FR-03).",
      "Vendors must be able to add, edit, and delete products (FR-04).",
      "Products should include images, descriptions, prices, and stock levels (FR-05).",
      "Users should be able to add/remove items from the cart (FR-06).",
      "Users should be able to apply discount codes (FR-07).",
      "Checkout must include billing and shipping information (FR-08).",
      "The system must integrate with third-party payment gateways (Stripe, PayPal, etc.) (FR-09).",
      "Users should receive a confirmation email after successful payment (FR-10).",
      "Users should be able to track their order status (FR-11).",
      "Admin should be able to manage and update order status (FR-12).",
      "Users should be able to rate and review purchased products (FR-13).",
      "Admin should have the ability to moderate reviews (FR-14)."
    ],
    "non_functional_requirements": [
      "The system should load product pages within 2 seconds (NFR-01).",
      "The system must handle 500+ transactions per second (NFR-02).",
      "The system must implement SSL/TLS encryption (NFR-03).",
      "The system must store passwords using bcrypt hashing (NFR-04).",
      "The system must implement role-based access control (RBAC) (NFR-05).",
      "The system must be accessible (WCAG 2.1 compliant) (NFR-06).",
      "The system must support multiple languages and currencies (NFR-07).",
      "The system must be modular and scalable (NFR-08).",
      "The system must support automated testing (NFR-09)."
    ],
    "constraints": [
      "The system must support at least 10,000 concurrent users (C-01).",
      "Payment processing should comply with PCI-DSS (C-02).",
      "The website must be mobile-responsive (C-03).",
      "The system will be a web-based application.",
      "Integrates with external services like payment gateways, email notifications, and inventory management.",
      "Database must be MySQL/PostgreSQL.",
      "Authentication will use OAuth 2.0, JWT.",
      "Server infrastructure will be cloud-based (AWS/GCP/Azure).",
      "Use CDN for faster content delivery.",
      "Logging and monitoring must use ELK Stack / CloudWatch.",
      "CI/CD pipelines must be used for deployment.",
      "The website must be SEO optimized."
    ],
    "uml_entities": [
      {
        "name": "User",
        "attributes": [
          "id: UUID",
          "email: String",
          "passwordHash: String",
          "role: UserRole (Customer, Vendor, Admin)",
          "registrationDate: DateTime"
        ],
        "methods": [
          "register(email, password)",
          "login(email, password)",
          "resetPassword(email)"
        ]
      },
      {
        "name": "Product",
        "attributes": [
          "id: UUID",
          "vendorId: UUID",
          "name: String",
          "description: Text",
          "images: List<String>",
          "price: BigDecimal",
          "stockLevel: Integer"
        ],
        "methods": [
          "add(vendorId, productData)",
          "edit(productId, productData)",
          "delete(productId)"
        ]
      },
      {
        "name": "ShoppingCart",
        "attributes": [
          "id: UUID",
          "userId: UUID",
          "items: List<CartItem>",
          "discountCode: String (optional)"
        ],
        "methods": [
          "addItem(productId, quantity)",
          "removeItem(productId)",
          "applyDiscount(code)"
        ]
      },
      {
        "name": "CartItem",
        "attributes": [
          "productId: UUID",
          "quantity: Integer"
        ],
        "methods": []
      },
      {
        "name": "Order",
        "attributes": [
          "id: UUID",
          "userId: UUID",
          "items: List<OrderItem>",
          "totalAmount: BigDecimal",
          "status: OrderStatus (Pending, Paid, Shipped, Delivered, Cancelled)",
          "billingInfo: Address",
          "shippingInfo: Address",
          "paymentDetails: PaymentInfo",
          "orderDate: DateTime"
        ],
        "methods": [
          "placeOrder()",
          "updateStatus(newStatus)",
          "trackStatus()"
        ]
      },
      {
        "name": "OrderItem",
        "attributes": [
          "productId: UUID",
          "quantity: Integer",
          "unitPrice: BigDecimal"
        ],
        "methods": []
      },
      {
        "name": "Review",
        "attributes": [
          "id: UUID",
          "userId: UUID",
          "productId: UUID",
          "rating: Integer (1-5)",
          "comment: Text",
          "reviewDate: DateTime",
          "status: ReviewStatus (Pending, Approved, Rejected)"
        ],
        "methods": [
          "create(userId, productId, rating, comment)",
          "moderate(reviewId, newStatus)"
        ]
      },
      {
        "name": "Vendor",
        "attributes": [
          "storeName: String"
        ],
        "methods": [
          "viewSalesReports()"
        ]
      },
      {
        "name": "Admin",
        "attributes": [],
        "methods": [
          "manageUsers()",
          "manageProducts()",
          "manageOrders()",
          "moderateReviews()",
          "manageSystemSettings()"
        ]
      },
      {
        "name": "PaymentGateway",
        "attributes": [
          "name: String",
          "apiEndpoint: URL"
        ],
        "methods": [
          "processPayment(amount, currency, paymentMethod, orderId)"
        ]
      },
      {
        "name": "EmailService",
        "attributes": [],
        "methods": [
          "sendConfirmationEmail(toEmail, orderDetails)"
        ]
      }
    ],
    "relationships": [
      {
        "from": "User",
        "to": "ShoppingCart",
        "type": "association",
        "label": "owns 1"
      },
      {
        "from": "User",
        "to": "Order",
        "type": "association",
        "label": "places many"
      },
      {
        "from": "User",
        "to": "Review",
        "type": "association",
        "label": "writes many"
      },
      {
        "from": "ShoppingCart",
        "to": "CartItem",
        "type": "composition",
        "label": "contains"
      },
      {
        "from": "CartItem",
        "to": "Product",
        "type": "association",
        "label": "references 1"
      },
      {
        "from": "Order",
        "to": "OrderItem",
        "type": "composition",
        "label": "contains"
      },
      {
        "from": "OrderItem",
        "to": "Product",
        "type": "association",
        "label": "references 1"
      },
      {
        "from": "Product",
        "to": "Vendor",
        "type": "association",
        "label": "added by 1"
      },
      {
        "from": "Product",
        "to": "Review",
        "type": "association",
        "label": "is reviewed by many"
      },
      {
        "from": "Order",
        "to": "PaymentGateway",
        "type": "association",
        "label": "uses for payment"
      },
      {
        "from": "Vendor",
        "to": "User",
        "type": "inheritance",
        "label": "is a"
      },
      {
        "from": "Admin",
        "to": "User",
        "type": "inheritance",
        "label": "is a"
      }
    ],
    "sequence_diagram": {
      "participants": [
        {
          "name": "Customer",
          "type": "actor"
        },
        {
          "name": "eCommerceWebsite",
          "type": "boundary"
        },
        {
          "name": "ShoppingCart",
          "type": "entity"
        },
        {
          "name": "Order",
          "type": "entity"
        },
        {
          "name": "PaymentGateway",
          "type": "external"
        },
        {
          "name": "EmailService",
          "type": "external"
        }
      ],
      "messages": [
        {
          "order": 1,
          "from": "Customer",
          "to": "eCommerceWebsite",
          "message": "browseProducts()"
        },
        {
          "order": 2,
          "from": "eCommerceWebsite",
          "to": "Customer",
          "message": "displayProducts(productCatalog)"
        },
        {
          "order": 3,
          "from": "Customer",
          "to": "eCommerceWebsite",
          "message": "addItemToCart(productId, quantity)"
        },
        {
          "order": 4,
          "from": "eCommerceWebsite",
          "to": "ShoppingCart",
          "message": "addOrUpdateItem(userId, productId, quantity)"
        },
        {
          "order": 5,
          "from": "ShoppingCart",
          "to": "eCommerceWebsite",
          "message": "itemAddedConfirmation()"
        },
        {
          "order": 6,
          "from": "eCommerceWebsite",
          "to": "Customer",
          "message": "displayCartConfirmation()"
        },
        {
          "order": 7,
          "from": "Customer",
          "to": "eCommerceWebsite",
          "message": "proceedToCheckout(billingInfo, shippingInfo, paymentMethod)"
        },
        {
          "order": 8,
          "from": "eCommerceWebsite",
          "to": "Order",
          "message": "createOrder(userId, cartItems, billingInfo, shippingInfo)"
        },
        {
          "order": 9,
          "from": "eCommerceWebsite",
          "to": "PaymentGateway",
          "message": "processPayment(totalAmount, paymentMethod)"
        },
        {
          "order": 10,
          "from": "PaymentGateway",
          "to": "eCommerceWebsite",
          "message": "paymentResult(success/failure)"
        },
        {
          "order": 11,
          "from": "eCommerceWebsite",
          "to": "Order",
          "message": "updateOrderStatus(orderId, 'Paid'/'Failed')"
        },
        {
          "order": 12,
          "from": "eCommerceWebsite",
          "to": "EmailService",
          "message": "sendOrderConfirmation(userId, orderDetails)"
        },
        {
          "order": 13,
          "from": "EmailService",
          "to": "eCommerceWebsite",
          "message": "emailSentConfirmation()"
        },
        {
          "order": 14,
          "from": "eCommerceWebsite",
          "to": "Customer",
          "message": "displayOrderConfirmation(orderId)"
        }
      ]
    },
    "use_case_diagram": {
      "actors": [
        {
          "name": "End Customer",
          "alias": "A_Customer"
        },
        {
          "name": "Vendor",
          "alias": "A_Vendor"
        },
        {
          "name": "Admin",
          "alias": "A_Admin"
        },
        {
          "name": "Payment Gateway",
          "alias": "A_PaymentGateway"
        },
        {
          "name": "Email Service",
          "alias": "A_EmailService"
        }
      ],
      "system_boundary": {
        "name": "eCommerce Website",
        "use_cases": [
          {
            "name": "Register and Log In",
            "alias": "UC_RegisterLogin"
          },
          {
            "name": "Reset Password",
            "alias": "UC_ResetPassword"
          },
          {
            "name": "Browse Products",
            "alias": "UC_BrowseProducts"
          },
          {
            "name": "Search Products",
            "alias": "UC_SearchProducts"
          },
          {
            "name": "Add Item to Cart",
            "alias": "UC_AddItemToCart"
          },
          {
            "name": "Remove Item from Cart",
            "alias": "UC_RemoveItemFromCart"
          },
          {
            "name": "Apply Discount Code",
            "alias": "UC_ApplyDiscountCode"
          },
          {
            "name": "Checkout",
            "alias": "UC_Checkout"
          },
          {
            "name": "Track Order Status",
            "alias": "UC_TrackOrder"
          },
          {
            "name": "Rate Product",
            "alias": "UC_RateProduct"
          },
          {
            "name": "Review Product",
            "alias": "UC_ReviewProduct"
          },
          {
            "name": "Add Product",
            "alias": "UC_AddProduct"
          },
          {
            "name": "Edit Product",
            "alias": "UC_EditProduct"
          },
          {
            "name": "Delete Product",
            "alias": "UC_DeleteProduct"
          },
          {
            "name": "View Sales Reports",
            "alias": "UC_ViewSalesReports"
          },
          {
            "name": "Manage Users",
            "alias": "UC_ManageUsers"
          },
          {
            "name": "Manage Order Status",
            "alias": "UC_ManageOrderStatus"
          },
          {
            "name": "Moderate Reviews",
            "alias": "UC_ModerateReviews"
          },
          {
            "name": "Process Payment",
            "alias": "UC_ProcessPayment"
          },
          {
            "name": "Send Order Confirmation Email",
            "alias": "UC_SendConfirmationEmail"
          }
        ]
      },
      "associations": [
        {
          "from": "A_Customer",
          "to": "UC_RegisterLogin"
        },
        {
          "from": "A_Customer",
          "to": "UC_ResetPassword"
        },
        {
          "from": "A_Customer",
          "to": "UC_BrowseProducts"
        },
        {
          "from": "A_Customer",
          "to": "UC_SearchProducts"
        },
        {
          "from": "A_Customer",
          "to": "UC_AddItemToCart"
        },
        {
          "from": "A_Customer",
          "to": "UC_RemoveItemFromCart"
        },
        {
          "from": "A_Customer",
          "to": "UC_ApplyDiscountCode"
        },
        {
          "from": "A_Customer",
          "to": "UC_Checkout"
        },
        {
          "from": "UC_Checkout",
          "to": "UC_ProcessPayment"
        },
        {
          "from": "A_PaymentGateway",
          "to": "UC_ProcessPayment"
        },
        {
          "from": "UC_ProcessPayment",
          "to": "UC_SendConfirmationEmail"
        },
        {
          "from": "A_EmailService",
          "to": "UC_SendConfirmationEmail"
        },
        {
          "from": "A_Customer",
          "to": "UC_TrackOrder"
        },
        {
          "from": "A_Customer",
          "to": "UC_RateProduct"
        },
        {
          "from": "A_Customer",
          "to": "UC_ReviewProduct"
        },
        {
          "from": "A_Vendor",
          "to": "UC_RegisterLogin"
        },
        {
          "from": "A_Vendor",
          "to": "UC_ResetPassword"
        },
        {
          "from": "A_Vendor",
          "to": "UC_AddProduct"
        },
        {
          "from": "A_Vendor",
          "to": "UC_EditProduct"
        },
        {
          "from": "A_Vendor",
          "to": "UC_DeleteProduct"
        },
        {
          "from": "A_Vendor",
          "to": "UC_ViewSalesReports"
        },
        {
          "from": "A_Admin",
          "to": "UC_RegisterLogin"
        },
        {
          "from": "A_Admin",
          "to": "UC_ResetPassword"
        },
        {
          "from": "A_Admin",
          "to": "UC_ManageUsers"
        },
        {
          "from": "A_Admin",
          "to": "UC_ManageOrderStatus"
        },
        {
          "from": "A_Admin",
          "to": "UC_AddProduct"
        },
        {
          "from": "A_Admin",
          "to": "UC_EditProduct"
        },
        {
          "from": "A_Admin",
          "to": "UC_DeleteProduct"
        },
        {
          "from": "A_Admin",
          "to": "UC_ModerateReviews"
        }
      ]
    }
  }
]

## Files
- `main.py`: Main rule-based Python code (your original code)
- `test_main.py`: Unit tests for the rule-based code
- `.github/workflows/python-tests.yml`: GitHub Actions workflow for testing

## Project Structure
This repository contains:
1. Your original rule-based code in `main.py`
2. Unit tests specifically designed to test your rule-based code
3. Automated testing via GitHub Actions

## Running Tests Locally

```bash
# Run unit tests
python -m unittest test_main.py -v

# Run with coverage (if coverage installed)
python -m coverage run -m unittest test_main.py
python -m coverage report
```

## Test Status

![Python Tests](https://github.com/yenulisiri/rule-based-test-4912fc00/actions/workflows/python-tests.yml/badge.svg)

View test results: https://github.com/yenulisiri/rule-based-test-4912fc00/actions

## What This Tests
This project tests your rule-based code against the specified test cases to validate:
- Correctness of business logic
- Proper error handling
- Expected functionality
- Edge cases and boundary conditions
