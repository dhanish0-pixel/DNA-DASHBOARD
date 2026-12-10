import os
import re
from sqlalchemy.orm import Session
from app.database import engine, SessionLocal, init_db
from app.models.user import User
from app.models.category import Category
from app.models.supplier import Supplier
from app.models.product import Product
from app.models.expense import Expense
from app.services.auth_service import get_password_hash
from app.config import settings

# 11 House of DNA watches created by the store owner
USER_STORE_PRODUCTS = [
  {
    "name": "GENEVE-SILVER BLACK DIAL",
    "sku": "SKU-876669",
    "barcode": "890001",
    "category_name": "Clothing & Apparel",
    "purchase_price": 650.0,
    "selling_price": 1499.0,
    "quantity": 1,
    "min_threshold": 0,
    "brand": "HUBLOT",
    "image_url": "/uploads/products/d1b39fa791f34328891c0c31be424ad4.png",
    "description": "Hublot Geneve Silver Black Dial Luxury Watch"
  },
  {
    "name": "GENEVE-SILVER GREEN DIAL",
    "sku": "SKU-442003",
    "barcode": "890002",
    "category_name": "Clothing & Apparel",
    "purchase_price": 650.0,
    "selling_price": 1499.0,
    "quantity": 1,
    "min_threshold": 0,
    "brand": "HUBLOT",
    "image_url": "/uploads/products/7d196b6f5f9c40f8b8a262087c20246c.png",
    "description": "Hublot Geneve Silver Green Dial Luxury Watch"
  },
  {
    "name": "GENEVE-BLACK BLUE DIAL",
    "sku": "SKU-607773",
    "barcode": "890003",
    "category_name": "Clothing & Apparel",
    "purchase_price": 750.0,
    "selling_price": 1599.0,
    "quantity": 1,
    "min_threshold": 0,
    "brand": "HUBLOT",
    "image_url": "/uploads/products/4c3b278e012b4e78a95819cac3910163.png",
    "description": "Hublot Geneve Black Blue Dial Luxury Edition"
  },
  {
    "name": "GENEVE-LEATHER BLACK DIAL",
    "sku": "SKU-762509",
    "barcode": "890004",
    "category_name": "Clothing & Apparel",
    "purchase_price": 650.0,
    "selling_price": 1499.0,
    "quantity": 1,
    "min_threshold": 0,
    "brand": "HUBLOT",
    "image_url": "/uploads/products/dd69a0f904a0461296070c0cf29015c9.png",
    "description": "Hublot Geneve Leather Strap Black Dial"
  },
  {
    "name": "GENEVE-SILVER LEATHER BLACK DIAL",
    "sku": "SKU-811231",
    "barcode": "890005",
    "category_name": "Clothing & Apparel",
    "purchase_price": 650.0,
    "selling_price": 1499.0,
    "quantity": 1,
    "min_threshold": 0,
    "brand": "HUBLOT",
    "image_url": "/uploads/products/b691edd4855b478193e41de156821428.png",
    "description": "Hublot Geneve Silver Case Leather Strap"
  },
  {
    "name": "GENEVE-ROSE GOLD BROWN DIAL",
    "sku": "SKU-865283",
    "barcode": "890006",
    "category_name": "Clothing & Apparel",
    "purchase_price": 650.0,
    "selling_price": 1599.0,
    "quantity": 1,
    "min_threshold": 0,
    "brand": "PATEK PHILLIPE",
    "image_url": "/uploads/products/abde73bea16d432dae297c4f33155485.png",
    "description": "Patek Philippe Geneve Rose Gold Brown Dial"
  },
  {
    "name": "GENEVE-SILVER AND GOLD GREEN DIAL",
    "sku": "SKU-951793",
    "barcode": "890007",
    "category_name": "Clothing & Apparel",
    "purchase_price": 650.0,
    "selling_price": 1499.0,
    "quantity": 1,
    "min_threshold": 0,
    "brand": "PATEK PHILLIPE",
    "image_url": "/uploads/products/7d71ca50a28f4c0d87447ba9d23f5bd2.png",
    "description": "Patek Philippe Geneve Dual Tone Green Dial"
  },
  {
    "name": "GMT BATMAN EDITION",
    "sku": "SKU-040871",
    "barcode": "890008",
    "category_name": "Clothing & Apparel",
    "purchase_price": 650.0,
    "selling_price": 1599.0,
    "quantity": 1,
    "min_threshold": 0,
    "brand": "ROLEX",
    "image_url": "/uploads/products/143603026a7f4bdf91b4106e0ed9814f.png",
    "description": "Rolex GMT Master II Batman Blue Black Bezel"
  },
  {
    "name": "GMT GOLD EDITION",
    "sku": "SKU-134152",
    "barcode": "890009",
    "category_name": "Clothing & Apparel",
    "purchase_price": 650.0,
    "selling_price": 1599.0,
    "quantity": 1,
    "min_threshold": 0,
    "brand": "ROLEX",
    "image_url": "/uploads/products/54c0d43e5bf74b9abfe4bdf54f2a6b3e.png",
    "description": "Rolex GMT Master Gold Luxury Edition"
  },
  {
    "name": "GMT PREMIUM EDITION",
    "sku": "SKU-184949",
    "barcode": "890010",
    "category_name": "Clothing & Apparel",
    "purchase_price": 650.0,
    "selling_price": 1899.0,
    "quantity": 1,
    "min_threshold": 0,
    "brand": "ROLEX",
    "image_url": "/uploads/products/fb408318b33746119e81b80cc24b2542.png",
    "description": "Rolex GMT Master Premium Black Dial Edition"
  },
  {
    "name": "GENEVE-SILVER BROWN DIAL",
    "sku": "SKU-319484",
    "barcode": "890011",
    "category_name": "Clothing & Apparel",
    "purchase_price": 650.0,
    "selling_price": 900.0,
    "quantity": 1,
    "min_threshold": 0,
    "brand": "HUBLOT",
    "image_url": "/uploads/products/d1b39fa791f34328891c0c31be424ad4.png",
    "description": "Hublot Geneve Silver Brown Dial Watch"
  }
]

def seed_database():
    print("Connecting to database and verifying tables...")
    init_db()
    db: Session = SessionLocal()

    try:
        # 1. Admin User
        admin_user = db.query(User).filter(User.username == "admin").first()
        if not admin_user:
            print("Creating administrator account (admin / admin123)...")
            admin_user = User(
                username="admin",
                email="admin@smartstore.in",
                hashed_password=get_password_hash("admin123"),
                full_name="Store Owner",
                role="admin",
                avatar_url="https://images.unsplash.com/photo-1534528741775-53994a69daeb?w=150&auto=format&fit=crop&q=80",
                is_active=True
            )
            db.add(admin_user)
            db.commit()
            db.refresh(admin_user)
            print("Admin account created successfully.")
        else:
            if not admin_user.is_active:
                admin_user.is_active = True
                db.commit()
            print("Admin account verified.")

        # 2. Categories
        categories_data = [
            ("Watches & Accessories", "Luxury, Sports, and Designer Wristwatches", "#F59E0B"),
            ("Clothing & Apparel", "Men, Women, and Kids Fashion", "#EC4899"),
            ("Electronics & Gadgets", "Smartphones, Audio, and Gadgets", "#3B82F6"),
            ("Footwear & Shoes", "Sneakers, Formal and Casual Shoes", "#10B981"),
            ("Bags & Luggage", "Backpacks, Satchels, Handbags", "#8B5CF6"),
            ("Home & Living", "Home decor, lighting, and furnishing", "#06B6D4"),
            ("Health & Beauty", "Cosmetics and personal care", "#EF4444"),
            ("General / Other", "Miscellaneous store inventory", "#64748B"),
        ]

        for cat_name, desc, color in categories_data:
            existing = db.query(Category).filter(Category.name == cat_name).first()
            if not existing:
                slug = re.sub(r'[^a-zA-Z0-9]+', '-', cat_name.strip().lower()).strip('-')
                db.add(Category(name=cat_name, slug=slug, description=desc, color=color))
        db.commit()
        print("Categories verified.")

        # 3. Suppliers
        suppliers_data = [
            ("Geneve Watch Distributors", "Rajesh Sharma", "+91 9820011223", "sales@genevewatch.in", "Mumbai, Maharashtra"),
            ("Luxury Imports Direct", "Vikram Patel", "+91 9876543210", "orders@luxuryimports.in", "Ahmedabad, Gujarat"),
            ("Apex Wholesale Hub", "Pooja Mehta", "+91 9811099887", "contact@apexwholesale.in", "Delhi NCR"),
        ]

        for s_name, cp, ph, em, addr in suppliers_data:
            existing = db.query(Supplier).filter(Supplier.name == s_name).first()
            if not existing:
                db.add(Supplier(name=s_name, contact_person=cp, phone=ph, email=em, address=addr))
        db.commit()
        print("Suppliers verified.")

        default_cat = db.query(Category).first()
        default_sup = db.query(Supplier).first()

        # 4. Products: ALWAYS ensure user's store products exist
        existing_products_count = db.query(Product).count()
        print(f"Current products in database: {existing_products_count}")
        
        # Insert any missing store products by SKU
        for pdata in USER_STORE_PRODUCTS:
            prod = db.query(Product).filter(Product.sku == pdata["sku"]).first()
            if not prod:
                cat = db.query(Category).filter(Category.name == pdata["category_name"]).first() or default_cat
                new_prod = Product(
                    name=pdata["name"],
                    sku=pdata["sku"],
                    barcode=pdata.get("barcode", ""),
                    category_id=cat.id if cat else 1,
                    supplier_id=default_sup.id if default_sup else None,
                    brand=pdata.get("brand", "House of DNA"),
                    purchase_price=pdata["purchase_price"],
                    selling_price=pdata["selling_price"],
                    quantity=pdata["quantity"],
                    min_threshold=pdata["min_threshold"],
                    image_url=pdata["image_url"],
                    description=pdata.get("description", ""),
                    is_active=True
                )
                db.add(new_prod)
                print(f"Seeded product: {pdata['name']} ({pdata['sku']})")
        db.commit()
        print(f"Total products verified in database: {db.query(Product).count()}")

        # 5. Operating Expenses
        if db.query(Expense).count() == 0:
            from datetime import date, timedelta
            sample_expenses = [
                Expense(
                    title="Store Monthly Rent",
                    category="Rent & Lease",
                    amount=45000.00,
                    date=date.today().replace(day=1),
                    payment_method="Bank Transfer",
                    description="Commercial showroom lease",
                    reference_no="RENT-001",
                    user_id=admin_user.id
                ),
                Expense(
                    title="Electricity Bill",
                    category="Utilities",
                    amount=8500.00,
                    date=date.today() - timedelta(days=10),
                    payment_method="UPI",
                    description="Monthly store power bill",
                    reference_no="ELEC-002",
                    user_id=admin_user.id
                ),
            ]
            for exp in sample_expenses:
                db.add(exp)
            db.commit()

        print("Database ready! Admin login: admin / admin123")

    except Exception as e:
        db.rollback()
        print(f"Error during seeding: {e}")
        raise e
    finally:
        db.close()

if __name__ == "__main__":
    seed_database()
