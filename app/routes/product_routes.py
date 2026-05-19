from datetime import datetime

from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from core.database import SessionLocal
from models.product_model import Product
from schemas.product_schema import ProductCreate

router = APIRouter(
    prefix="/products",
    tags=["Products"]
)


# ---------------- DATABASE DEPENDENCY ---------------- #

def get_db():
    db = SessionLocal()

    try:
        yield db

    finally:
        db.close()


# ---------------- CREATE PRODUCT ---------------- #

@router.post("/")
def create_product(
    product: ProductCreate,
    db: Session = Depends(get_db)
):

    try:

        new_product = Product(
            name=product.name,
            description=product.description,
            price=product.price,
            stock=product.stock,
        )

        db.add(new_product)

        db.commit()

        db.refresh(new_product)

        return {
            "success": True,
            "message": "Product created successfully",
            "timestamp": int(datetime.utcnow().timestamp()),
            "data": {
                "id": new_product.id,
                "name": new_product.name,
                "description": new_product.description,
                "price": new_product.price,
                "stock": new_product.stock,
            },
        }

    except Exception as e:

        db.rollback()

        raise HTTPException(
            status_code=500,
            detail=str(e)
        )


# ---------------- GET ALL PRODUCTS ---------------- #

@router.get("/")
def get_products(
    db: Session = Depends(get_db)
):

    products = (
        db.query(Product)
        .order_by(Product.id)
        .all()
    )

    return {
        "success": True,
        "count": len(products),
        "products": products,
    }


# ---------------- UPDATE LIKE STATUS ---------------- #

@router.patch("/{product_id}/liked")
def update_liked_product(
    product_id: int,
    liked: bool,
    db: Session = Depends(get_db)
):

    product = (
        db.query(Product)
        .filter(Product.id == product_id)
        .first()
    )

    if not product:
        raise HTTPException(
            status_code=404,
            detail="Product not found"
        )

    product.liked = liked

    db.commit()

    return {
        "success": True,
        "message": "Product like status updated",
    }


# ---------------- GET LIKED PRODUCTS ---------------- #

@router.get("/liked")
def get_liked_products(
    db: Session = Depends(get_db)
):

    products = (
        db.query(Product)
        .filter(Product.liked == True)
        .order_by(Product.id.desc())
        .all()
    )

    return {
        "success": True,
        "count": len(products),
        "products": products,
    }


# ---------------- UPDATE CART STATUS ---------------- #

@router.patch("/{product_id}/cart")
def update_cart_product(
    product_id: int,
    isCart: bool,
    db: Session = Depends(get_db)
):

    product = (
        db.query(Product)
        .filter(Product.id == product_id)
        .first()
    )

    if not product:
        raise HTTPException(
            status_code=404,
            detail="Product not found"
        )

    product.isCart = isCart

    db.commit()

    return {
        "success": True,
        "message": "Cart updated",
    }


# ---------------- GET CART PRODUCTS ---------------- #

@router.get("/cart")
def get_cart_products(
    db: Session = Depends(get_db)
):

    products = (
        db.query(Product)
        .filter(Product.isCart == True)
        .order_by(Product.id.desc())
        .all()
    )

    return {
        "success": True,
        "count": len(products),
        "products": products,
    }