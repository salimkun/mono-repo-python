# Artaku - Product Management System

Sistem manajemen produk dengan REST API backend (FastAPI) dan web UI (Flask).

## Struktur Proyek

```
artaku/
├── backend/          # FastAPI REST API
├── frontend/         # Flask Web UI
├── docker-compose.yml
└── README.md
```

## Fitur

### Backend (FastAPI)
- REST API untuk manajemen produk
- Database MySQL
- Swagger documentation
- Input validation dan error handling

### Frontend (Flask)
- Web UI untuk mengelola produk
- Responsive design
- CRUD operations

## Quick Start

### Menggunakan Docker (Recommended)

1. Clone repository
2. Jalankan dengan Docker Compose:
```bash
docker-compose up -d
```

3. Akses aplikasi:
- Backend API: http://localhost:8000
- Frontend UI: http://localhost:5000
- Swagger Docs: http://localhost:8000/docs

### Manual Setup

#### Backend
```bash
cd backend
pip install -r requirements.txt
python main.py
```

#### Frontend
```bash
cd frontend
pip install -r requirements.txt
python app.py
```

## API Endpoints

- `GET /products` - Daftar semua produk (dengan pagination)
- `GET /products/{id}` - Detail produk
- `POST /products` - Tambah produk baru
- `PUT /products/{id}` - Update produk
- `DELETE /products/{id}` - Hapus produk

## Response Format

Semua API menggunakan format response yang konsisten:

```json
{
  "status": 200,
  "message": "Berhasil",
  "data": { ... },
  "pagination": {
    "page": 1,
    "limit": 10,
    "total_data": 25,
    "total_pages": 3,
    "has_next": true,
    "has_prev": false
  }
}
```

## Database Schema (DDL)

### Products Table

```sql
CREATE TABLE products (
    id INT AUTO_INCREMENT PRIMARY KEY,
    name VARCHAR(100) NOT NULL,
    price FLOAT NOT NULL,
    quantity INT NOT NULL
);
```

### Indexes

```sql
-- Primary key index (otomatis)
ALTER TABLE products ADD PRIMARY KEY (id);

-- Index untuk pencarian berdasarkan nama
CREATE INDEX idx_products_name ON products(name);

-- Index untuk sorting berdasarkan harga
CREATE INDEX idx_products_price ON products(price);
```

### Sample Data

```sql
INSERT INTO products (name, price, quantity) VALUES
('Laptop Asus', 8000000.00, 5),
('Mouse Logitech', 150000.00, 20),
('Keyboard Mechanical', 500000.00, 10),
('Monitor Samsung', 3000000.00, 8),
('Webcam Logitech', 800000.00, 15);
```

## Environment Variables

Lihat file `.env.example` di setiap direktori untuk konfigurasi environment variables.
