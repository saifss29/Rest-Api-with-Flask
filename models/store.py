from db import db

class StoreModel(db.Model):
    __tablename__ ="stores"


    id = db.column(db.integer, primary_key=True)
    name = db.column(db.string(80), unique=True, nullable=False)
    items = db.relationship("ItemModel", back_populates="store", lazy="dynamic")