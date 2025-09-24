from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from database import get_db
from services import ProductService
from schemas import ProductCreate, ProductUpdate, ProductResponse
from response_schemas import ProductListResponse, ProductDetailResponse, ProductCreateResponse, ProductUpdateResponse, ProductDeleteResponse
from typing import List

router = APIRouter(prefix="/products", tags=["Products"])

def get_product_service(db: Session = Depends(get_db)) -> ProductService:
    """Dependency injection untuk ProductService"""
    return ProductService(db)

@router.get("/", response_model=ProductListResponse)
async def get_products(
    page: int = 1, 
    limit: int = 10, 
    service: ProductService = Depends(get_product_service)
):
    """Mengambil daftar semua produk dengan pagination"""
    return service.get_all_products(page, limit)

@router.get("/{product_id}", response_model=ProductDetailResponse)
async def get_product(
    product_id: int, 
    service: ProductService = Depends(get_product_service)
):
    """Mengambil detail produk berdasarkan ID"""
    return service.get_product_by_id(product_id)

@router.post("/", response_model=ProductCreateResponse)
async def create_product(
    product: ProductCreate, 
    service: ProductService = Depends(get_product_service)
):
    """Menambahkan produk baru"""
    return service.create_product(product)

@router.put("/{product_id}", response_model=ProductUpdateResponse)
async def update_product(
    product_id: int, 
    product: ProductUpdate, 
    service: ProductService = Depends(get_product_service)
):
    """Memperbarui data produk berdasarkan ID"""
    return service.update_product(product_id, product)

@router.delete("/{product_id}", response_model=ProductDeleteResponse)
async def delete_product(
    product_id: int, 
    service: ProductService = Depends(get_product_service)
):
    """Menghapus produk berdasarkan ID"""
    return service.delete_product(product_id)
