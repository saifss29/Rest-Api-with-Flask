from db import db

class ItemModel(db.Model):
    __tablename__ = "items"

    id = db.Colum(db.Integer, primary_key=True)
    name = db.Colum(db.String(80), nullable=False)
    price = db.Colum(db.Float(precision=2), unique=False, nullable=False)
    store_id = db.Colum(db.Integer, db.ForeignKey("stores.id"), unique=False, nullable=False)
    store = db.relationship("StoreModel", back_populates="items")