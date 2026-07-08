from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, DeclarativeBase
# connect string

DATABASE_URL = "mysql+pymysql://root:01884814110Loc*@localhost:3306/ecommerce_db"


Engine = create_engine(DATABASE_URL)
SessionLocal = sessionmaker(
    autoflush=True,
    bind=Engine,
    autocommit=False
)


class Base(DeclarativeBase):
    pass


# thiếp lập vòng đời
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()
