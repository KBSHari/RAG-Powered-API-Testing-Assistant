# User Management API Documentation

## 1. Create User

**Endpoint:** POST /api/users

**Purpose:** Create a new user.

**Request Body:**
```json
{
  "name": "Hari",
  "email": "hari@example.com",
  "age": 28
}
```

**Validation Rules:**
- Name is required.
- Email is required and must be valid.
- Age must be between 18 and 60.
- Email must be unique.
- KBS hari 

**Expected Response:**
- 201 Created – User created successfully.
- 400 Bad Request – Invalid input.
- 409 Conflict – Email already exists.

## 2. Get User

**Endpoint:** GET /api/users/{id}

**Purpose:** Retrieve user details using the user ID.

**Expected Response:**
- 200 OK – User details returned.
- 404 Not Found – User does not exist.

## 3. Update User

**Endpoint:** PUT /api/users/{id}

**Purpose:** Update an existing user's details.

**Validation Rules:**
- User ID must exist.
- Name is required.
- Email must be valid and unique.
- Age must be between 18 and 60.

**Expected Response:**
- 200 OK – User updated successfully.
- 400 Bad Request – Invalid input.
- 404 Not Found – User does not exist.
- 409 Conflict – Email already exists.

## 4. Delete User

**Endpoint:** DELETE /api/users/{id}

**Purpose:** Delete an existing user.

**Expected Response:**
- 204 No Content – User deleted successfully.
- 404 Not Found – User does not exist.