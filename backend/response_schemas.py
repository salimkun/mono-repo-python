from pydantic import BaseModel
from typing import Any, Optional, List
from enum import Enum

class StatusCode(int, Enum):
    SUCCESS = 200
    CREATED = 201
    BAD_REQUEST = 400
    NOT_FOUND = 404
    INTERNAL_SERVER_ERROR = 500

class BaseResponse(BaseModel):
    status: int
    message: str
    data: Optional[Any] = None

class SuccessResponse(BaseResponse):
    status: int = StatusCode.SUCCESS
    message: str = "Berhasil"

class CreatedResponse(BaseResponse):
    status: int = StatusCode.CREATED
    message: str = "Data berhasil dibuat"

class ErrorResponse(BaseResponse):
    status: int = StatusCode.BAD_REQUEST
    message: str = "Terjadi kesalahan"

class NotFoundResponse(BaseResponse):
    status: int = StatusCode.NOT_FOUND
    message: str = "Data tidak ditemukan"

class ServerErrorResponse(BaseResponse):
    status: int = StatusCode.INTERNAL_SERVER_ERROR
    message: str = "Terjadi kesalahan server"

# Response schemas untuk products
class PaginationData(BaseModel):
    page: int
    limit: int
    total_data: int
    total_pages: int
    has_next: bool
    has_prev: bool

class ProductListResponse(BaseResponse):
    status: int = StatusCode.SUCCESS
    message: str = "Daftar produk berhasil diambil"
    data: List[Any] = []
    pagination: Optional[PaginationData] = None

class ProductDetailResponse(BaseResponse):
    status: int = StatusCode.SUCCESS
    message: str = "Detail produk berhasil diambil"
    data: Any = None

class ProductCreateResponse(BaseResponse):
    status: int = StatusCode.CREATED
    message: str = "Produk berhasil ditambahkan"
    data: Any = None

class ProductUpdateResponse(BaseResponse):
    status: int = StatusCode.SUCCESS
    message: str = "Produk berhasil diperbarui"
    data: Any = None

class ProductDeleteResponse(BaseResponse):
    status: int = StatusCode.SUCCESS
    message: str = "Produk berhasil dihapus"
    data: Optional[dict] = None
