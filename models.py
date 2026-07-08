from database import Base
from sqlalchemy import String, Boolean, DateTime
from sqlalchemy.orm import Mapped, mapped_column
from datetime import datetime


# định nghĩa bảng ánh xạ tới database
class DiscountModel(Base):

    __tablename__ = "discounts"

    discount_id: Mapped[int] = mapped_column(
        primary_key=True, autoincrement=True)
    discount_code: Mapped[str] = mapped_column(String(50))
    is_deleted: Mapped[bool] = mapped_column(default=False)
    deleted_at: Mapped[datetime | None] = mapped_column(
        DateTime, default=None, nullable=True)
