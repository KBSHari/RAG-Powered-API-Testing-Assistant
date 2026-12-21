# Order Management API

## 1. Create Order

**Endpoint:** POST /api/orders

**Validation Rules:**
- Customer ID is required.
- Product ID is required.
- Quantity must be greater than zero.

**Expected Response:**
- 201 Created – Order created successfully.
- 400 Bad Request – Invalid input.
- KBS order successful 