from sqlalchemy import create_engine, String
from sqlalchemy.orm import declarative_base, sessionmaker, Mapped, mapped_column
from dotenv import load_dotenv
import os

load_dotenv()

DB_URL = os.getenv('DB_URL')

Base = declarative_base()

engine = create_engine(DB_URL)
Session = sessionmaker(engine)

class Product(Base):
    __tablename__ = 'products'

    id: Mapped[int] = mapped_column(primary_key=True)
    title: Mapped[str] = mapped_column(String(30))
    year: Mapped[int] = mapped_column()
    genre: Mapped[str] = mapped_column(String(50))
    rating: Mapped[float] = mapped_column()
    director: Mapped[str] = mapped_column(String(60))
    duration_min: Mapped[int] = mapped_column()
    

def get_db():
    db = Session()
    try:
        yield db
    finally:
        db.close()


# if __name__ == '__main__':
    # Base.metadata.create_all(bind=engine)
