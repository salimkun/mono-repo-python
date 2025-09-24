from sqlalchemy.orm import Session
from repository import ProductRepository
from schemas import ProductCreate, ProductUpdate, ProductResponse
from response_schemas import (
    ProductListResponse, ProductDetailResponse, ProductCreateResponse,
    ProductUpdateResponse, ProductDeleteResponse, ErrorResponse, NotFoundResponse,
    PaginationData
)
from typing import List, Optional
from fastapi import HTTPException

class ProductService:
    def __init__(self, db: Session):
        self.repository = ProductRepository(db)
    
    def get_all_products(self, page: int = 1, limit: int = 10) -> ProductListResponse:
        """Mengambil daftar semua produk dengan pagination"""
        try:
            # Validasi parameter
            if page < 1:
                page = 1
            if limit < 1 or limit > 100:
                limit = 10
            
            # Hitung offset
            skip = (page - 1) * limit
            
            # Ambil data dan total count
            products = self.repository.get_all(skip, limit)
            total_data = self.repository.count()
            
            # Hitung pagination
            total_pages = (total_data + limit - 1) // limit  # Ceiling division
            has_next = page < total_pages
            has_prev = page > 1
            
            # Convert ke response format
            product_responses = [ProductResponse.from_orm(product) for product in products]
            
            # Buat pagination data
            pagination = PaginationData(
                page=page,
                limit=limit,
                total_data=total_data,
                total_pages=total_pages,
                has_next=has_next,
                has_prev=has_prev
            )
            
            return ProductListResponse(
                status=200,
                message="Daftar produk berhasil diambil",
                data=product_responses,
                pagination=pagination
            )
        except Exception as e:
            return ProductListResponse(
                status=500,
                message=f"Gagal mengambil daftar produk: {str(e)}",
                data=[],
                pagination=None
            )
    
    def get_product_by_id(self, product_id: int) -> ProductDetailResponse:
        """Mengambil detail produk berdasarkan ID"""
        try:
            product = self.repository.get_by_id(product_id)
            if not product:
                return ProductDetailResponse(
                    status=404,
                    message="Produk tidak ditemukan",
                    data=None
                )
            
            return ProductDetailResponse(
                status=200,
                message="Detail produk berhasil diambil",
                data=ProductResponse.from_orm(product)
            )
        except Exception as e:
            return ProductDetailResponse(
                status=500,
                message=f"Gagal mengambil detail produk: {str(e)}",
                data=None
            )
    
    def create_product(self, product_data: ProductCreate) -> ProductCreateResponse:
        """Menambahkan produk baru"""
        try:
            product = self.repository.create(product_data.dict())
            return ProductCreateResponse(
                status=201,
                message="Produk berhasil ditambahkan",
                data=ProductResponse.from_orm(product)
            )
        except Exception as e:
            return ProductCreateResponse(
                status=400,
                message=f"Gagal menambahkan produk: {str(e)}",
                data=None
            )
    
    def update_product(self, product_id: int, product_data: ProductUpdate) -> ProductUpdateResponse:
        """Memperbarui data produk berdasarkan ID"""
        try:
            existing_product = self.repository.get_by_id(product_id)
            if not existing_product:
                return ProductUpdateResponse(
                    status=404,
                    message="Produk tidak ditemukan",
                    data=None
                )
            
            update_data = product_data.dict(exclude_unset=True)
            if not update_data:
                return ProductUpdateResponse(
                    status=400,
                    message="Tidak ada data untuk diperbarui",
                    data=None
                )
            
            updated_product = self.repository.update(product_id, update_data)
            return ProductUpdateResponse(
                status=200,
                message="Produk berhasil diperbarui",
                data=ProductResponse.from_orm(updated_product)
            )
        except Exception as e:
            return ProductUpdateResponse(
                status=500,
                message=f"Gagal memperbarui produk: {str(e)}",
                data=None
            )
    
    def delete_product(self, product_id: int) -> ProductDeleteResponse:
        """Menghapus produk berdasarkan ID"""
        try:
            existing_product = self.repository.get_by_id(product_id)
            if not existing_product:
                return ProductDeleteResponse(
                    status=404,
                    message="Produk tidak ditemukan",
                    data=None
                )
            
            success = self.repository.delete(product_id)
            if not success:
                return ProductDeleteResponse(
                    status=500,
                    message="Gagal menghapus produk",
                    data=None
                )
            
            return ProductDeleteResponse(
                status=200,
                message="Produk berhasil dihapus",
                data={"deleted_id": product_id}
            )
        except Exception as e:
            return ProductDeleteResponse(
                status=500,
                message=f"Gagal menghapus produk: {str(e)}",
                data=None
            )
    
    def get_products_count(self) -> int:
        """Mengambil total jumlah produk"""
        return self.repository.count()


