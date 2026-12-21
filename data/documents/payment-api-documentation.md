# Payment API Documentation

## 1. Process Payment

**Endpoint:** POST /api/payments

**Validation Rules:**
- Payment amount is required.
- Payment amount must be greater than zero.
- Payment method is required.

**Expected Response:**
- 201 Created – Payment processed successfully.
- 400 Bad Request – Invalid payment details.
- New API docs through UI
- KBS Payment successfully 