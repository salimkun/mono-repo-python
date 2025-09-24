from sqlalchemy.orm import Session
from models import Product
from typing import List, Optional

class ProductRepository:
    def __init__(self, db: Session):
        self.db = db
    
    def get_all(self, skip: int = 0, limit: int = 100) -> List[Product]:
        """Mengambil semua produk dengan pagination"""
        return self.db.query(Product).offset(skip).limit(limit).all()
    
    def get_by_id(self, product_id: int) -> Optional[Product]:
        """Mengambil produk berdasarkan ID"""
        return self.db.query(Product).filter(Product.id == product_id).first()
    
    def create(self, product_data: dict) -> Product:
        """Membuat produk baru"""
        db_product = Product(**product_data)
        self.db.add(db_product)
        self.db.commit()
        self.db.refresh(db_product)
        return db_product
    
    def update(self, product_id: int, product_data: dict) -> Optional[Product]:
        """Memperbarui produk berdasarkan ID"""
        db_product = self.get_by_id(product_id)
        if db_product:
            for field, value in product_data.items():
                setattr(db_product, field, value)
            self.db.commit()
            self.db.refresh(db_product)
        return db_product
    
    def delete(self, product_id: int) -> bool:
        """Menghapus produk berdasarkan ID"""
        db_product = self.get_by_id(product_id)
        if db_product:
            self.db.delete(db_product)
            self.db.commit()
            return True
        return False
    
    def count(self) -> int:
        """Menghitung total produk"""
        return self.db.query(Product).count()


