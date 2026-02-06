# BizForge API Reference

Complete API documentation for BizForge platform.

## Base URL

```
http://localhost:8000
```

## Authentication

All endpoints except `/api/auth/register` and `/api/auth/login` require authentication.

### Headers

```http
Authorization: Bearer <your_jwt_token>
Content-Type: application/json
```

---

## Authentication Endpoints

### Register User

Create a new user account.

**Endpoint**: `POST /api/auth/register`

**Request Body**:
```json
{
  "email": "user@example.com",
  "username": "johndoe",
  "password": "securepassword123"
}
```

**Response** (201 Created):
```json
{
  "id": 1,
  "email": "user@example.com",
  "username": "johndoe",
  "created_at": "2026-02-06T18:00:00Z"
}
```

**Errors**:
- `400` - Email already registered or username taken
- `422` - Validation error

---

### Login

Authenticate and receive JWT token.

**Endpoint**: `POST /api/auth/login`

**Request Body** (form-urlencoded):
```
username=johndoe
password=securepassword123
```

**Response** (200 OK):
```json
{
  "access_token": "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9...",
  "token_type": "bearer"
}
```

**Errors**:
- `401` - Incorrect username or password

---

### Get Current User

Get authenticated user information.

**Endpoint**: `GET /api/auth/me`

**Headers**: Requires authentication

**Response** (200 OK):
```json
{
  "id": 1,
  "email": "user@example.com",
  "username": "johndoe",
  "created_at": "2026-02-06T18:00:00Z"
}
```

---

## AI Generation Endpoints

### Generate Brand Names

Generate AI-powered brand names.

**Endpoint**: `POST /api/generate/brand`

**Headers**: Requires authentication

**Request Body**:
```json
{
  "industry": "Tech Startup",
  "keywords": "innovation, cloud, future",
  "style": "modern"
}
```

**Parameters**:
- `industry` (string, required): Business industry or niche
- `keywords` (string, required): Keywords and values
- `style` (string, optional): Style preference
  - Options: `modern`, `playful`, `professional`, `creative`, `tech`
  - Default: `modern`

**Response** (200 OK):
```json
{
  "names": [
    {
      "name": "CloudForge",
      "description": "Innovative cloud solutions platform"
    },
    {
      "name": "FutureStack",
      "description": "Next-generation technology stack"
    }
  ],
  "model": "llama-3.3-70b"
}
```

---

### Generate Logo Concept

Generate logo design concepts.

**Endpoint**: `POST /api/generate/logo`

**Headers**: Requires authentication

**Request Body**:
```json
{
  "brand_name": "CloudForge",
  "industry": "Technology",
  "style": "modern"
}
```

**Parameters**:
- `brand_name` (string, required): Your brand name
- `industry` (string, required): Industry or niche
- `style` (string, optional): Design style
  - Options: `modern`, `vintage`, `bold`, `organic`, `tech`, `playful`
  - Default: `modern`

**Response** (200 OK):
```json
{
  "concept": {
    "concept": "Minimalist cloud icon with geometric shapes",
    "colors": ["#1E40AF", "#3B82F6", "#60A5FA", "#93C5FD", "#DBEAFE"],
    "typography": "Sans-serif, modern, clean lines",
    "symbols": ["Cloud", "Upward arrow", "Connected nodes"]
  },
  "model": "llama-3.3-70b"
}
```

---

### Generate Content

Generate marketing content.

**Endpoint**: `POST /api/generate/content`

**Headers**: Requires authentication

**Request Body**:
```json
{
  "content_type": "tagline",
  "brand_name": "CloudForge",
  "topic": "Cloud infrastructure platform",
  "tone": "professional"
}
```

**Parameters**:
- `content_type` (string, required): Type of content
  - Options: `tagline`, `description`, `social`, `email`
- `brand_name` (string, required): Brand name
- `topic` (string, required): Topic or product
- `tone` (string, optional): Content tone
  - Options: `professional`, `casual`, `enthusiastic`, `authoritative`, `playful`
  - Default: `professional`

**Response** (200 OK):
```json
{
  "content": "CloudForge: Building the Future of Cloud Infrastructure",
  "type": "tagline",
  "model": "llama-3.3-70b"
}
```

---

### Analyze Sentiment

Analyze text sentiment.

**Endpoint**: `POST /api/analyze/sentiment`

**Headers**: Requires authentication

**Request Body**:
```json
{
  "text": "This product is absolutely amazing! I love it."
}
```

**Parameters**:
- `text` (string, required): Text to analyze (min 5 characters)

**Response** (200 OK):
```json
{
  "sentiment": "positive",
  "score": 0.9876,
  "model": "distilbert-sst2"
}
```

**Sentiment Values**:
- `positive` - Positive sentiment
- `negative` - Negative sentiment
- `neutral` - Neutral sentiment

---

### AI Chat

Chat with AI brand strategist.

**Endpoint**: `POST /api/chat`

**Headers**: Requires authentication

**Request Body**:
```json
{
  "message": "How can I improve my brand positioning?",
  "context": "Tech startup in cloud infrastructure"
}
```

**Parameters**:
- `message` (string, required): User message
- `context` (string, optional): Conversation context

**Response** (200 OK):
```json
{
  "response": "To improve your brand positioning in cloud infrastructure...",
  "model": "llama-3.3-70b"
}
```

---

## Saved Items Endpoints

### Save Item

Save a brand asset.

**Endpoint**: `POST /api/saved`

**Headers**: Requires authentication

**Request Body**:
```json
{
  "item_type": "brand_name",
  "content": "CloudForge",
  "metadata": "{\"description\": \"Cloud platform name\"}"
}
```

**Parameters**:
- `item_type` (string, required): Type of item
  - Options: `brand_name`, `logo`, `content`, `sentiment`
- `content` (string, required): Item content
- `metadata` (string, optional): JSON metadata

**Response** (201 Created):
```json
{
  "id": 1,
  "item_type": "brand_name",
  "content": "CloudForge",
  "metadata": "{\"description\": \"Cloud platform name\"}",
  "created_at": "2026-02-06T18:00:00Z"
}
```

---

### Get Saved Items

Get all saved items for current user.

**Endpoint**: `GET /api/saved`

**Headers**: Requires authentication

**Response** (200 OK):
```json
[
  {
    "id": 1,
    "item_type": "brand_name",
    "content": "CloudForge",
    "metadata": null,
    "created_at": "2026-02-06T18:00:00Z"
  }
]
```

---

### Delete Saved Item

Delete a saved item.

**Endpoint**: `DELETE /api/saved/{item_id}`

**Headers**: Requires authentication

**Response** (204 No Content)

**Errors**:
- `404` - Item not found

---

## Brand Projects Endpoints

### Create Project

Create a brand project.

**Endpoint**: `POST /api/projects`

**Headers**: Requires authentication

**Request Body**:
```json
{
  "project_name": "CloudForge Brand",
  "brand_name": "CloudForge",
  "tagline": "Building the Future",
  "logo_data": "{...}",
  "color_palette": "{...}",
  "content": "{...}"
}
```

**Response** (201 Created):
```json
{
  "id": 1,
  "project_name": "CloudForge Brand",
  "brand_name": "CloudForge",
  "tagline": "Building the Future",
  "logo_data": "{...}",
  "color_palette": "{...}",
  "content": "{...}",
  "created_at": "2026-02-06T18:00:00Z",
  "updated_at": "2026-02-06T18:00:00Z"
}
```

---

### Get All Projects

Get all projects for current user.

**Endpoint**: `GET /api/projects`

**Headers**: Requires authentication

**Response** (200 OK):
```json
[
  {
    "id": 1,
    "project_name": "CloudForge Brand",
    "brand_name": "CloudForge",
    ...
  }
]
```

---

### Get Project

Get a specific project.

**Endpoint**: `GET /api/projects/{project_id}`

**Headers**: Requires authentication

**Response** (200 OK):
```json
{
  "id": 1,
  "project_name": "CloudForge Brand",
  ...
}
```

**Errors**:
- `404` - Project not found

---

### Update Project

Update a project.

**Endpoint**: `PUT /api/projects/{project_id}`

**Headers**: Requires authentication

**Request Body**:
```json
{
  "tagline": "New tagline here"
}
```

**Response** (200 OK):
```json
{
  "id": 1,
  "project_name": "CloudForge Brand",
  "tagline": "New tagline here",
  ...
}
```

---

### Delete Project

Delete a project.

**Endpoint**: `DELETE /api/projects/{project_id}`

**Headers**: Requires authentication

**Response** (204 No Content)

---

## Health Check

### Health Check

Check API health status.

**Endpoint**: `GET /api/health`

**Response** (200 OK):
```json
{
  "status": "healthy",
  "version": "1.0.0",
  "ai_services": {
    "groq": true,
    "huggingface": true
  }
}
```

---

## Error Responses

All endpoints may return the following errors:

### 400 Bad Request
```json
{
  "detail": "Email already registered"
}
```

### 401 Unauthorized
```json
{
  "detail": "Could not validate credentials"
}
```

### 404 Not Found
```json
{
  "detail": "Item not found"
}
```

### 422 Validation Error
```json
{
  "detail": [
    {
      "loc": ["body", "email"],
      "msg": "value is not a valid email address",
      "type": "value_error.email"
    }
  ]
}
```

### 500 Internal Server Error
```json
{
  "detail": "Internal server error"
}
```

---

## Rate Limiting

Currently no rate limiting is implemented. For production, consider adding rate limiting middleware.

## Pagination

Currently no pagination is implemented. All list endpoints return all items. For production with large datasets, implement pagination.

---

**For interactive API documentation, visit**: http://localhost:8000/docs
