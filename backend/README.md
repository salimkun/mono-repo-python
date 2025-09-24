# Backend - Artaku Product Management API

Backend REST API menggunakan FastAPI dengan arsitektur yang terorganisir.

## Struktur Proyek

```
backend/
├── main.py                    # Root application
├── models.py                  # Database models
├── schemas.py                 # Pydantic schemas
├── database.py               # Database configuration
├── repository/               # Data access layer
│   ├── __init__.py
│   └── product_repository.py
├── services/                 # Business logic layer
│   ├── __init__.py
│   └── product_service.py
├── handlers/                 # API endpoints layer
│   ├── __init__.py
│   └── product_handler.py
├── requirements.txt
├── Dockerfile
└── env.example
```

## Arsitektur

### 1. **Models** (`models.py`)
- Database models menggunakan SQLAlchemy
- Mendefinisikan struktur tabel

### 2. **Schemas** (`schemas.py`)
- Pydantic models untuk request/response validation
- Input validation dan serialization

### 3. **Database** (`database.py`)
- Database configuration
- Session management
- Connection pooling

### 4. **Repository Layer** (`repository/`)
- Data access layer
- Database operations
- CRUD operations untuk setiap entity

### 5. **Service Layer** (`services/`)
- Business logic layer
- Validation rules
- Data transformation
- Error handling

### 6. **Handler Layer** (`handlers/`)
- API endpoints
- Request/response handling
- Dependency injection
- Route definitions

### 7. **Root Application** (`main.py`)
- FastAPI application setup
- Middleware configuration
- Router registration
- Application startup

## Keuntungan Arsitektur Ini

1. **Separation of Concerns**: Setiap layer memiliki tanggung jawab yang jelas
2. **Testability**: Mudah untuk unit testing setiap layer
3. **Maintainability**: Kode lebih mudah dipelihara dan diupdate
4. **Scalability**: Mudah menambah fitur baru
5. **Reusability**: Service dan repository bisa digunakan ulang

## API Endpoints

- `GET /` - Root endpoint
- `GET /products` - Daftar semua produk
- `GET /products/{id}` - Detail produk
- `POST /products` - Tambah produk baru
- `PUT /products/{id}` - Update produk
- `DELETE /products/{id}` - Hapus produk

## Swagger Documentation

Akses dokumentasi API di: http://localhost:8000/docs


