from models import DiscountModel
from sqlalchemy.orm import Session
from datetime import datetime, timezone
from fastapi import HTTPException, status

# xóa


def delete_discount_service(db: Session, discount_id: int):

    target_discount_db = db.query(DiscountModel).filter(
        DiscountModel.discount_id == discount_id).first()

    if not target_discount_db:
        return False

    # có thì thực hiện xóa mềm
    try:
        # 🌟 2. Thực hiện xóa mềm và áp dụng chuẩn múi giờ UTC
        target_discount_db.is_deleted = True
        target_discount_db.deleted_at = datetime.now(timezone.utc)

        db.commit() # Lưu thật xuống đĩa cứng
        db.refresh(target_discount_db)
        
        # 🌟 3. Senior Tip: Rã gói Object thành Dict sạch để an toàn dữ liệu đầu ra
        return {
            "discount_id": target_discount_db.discount_id,
            "discount_code": target_discount_db.discount_code,
            "is_deleted": target_discount_db.is_deleted,
            "deleted_at": target_discount_db.deleted_at.isoformat() if target_discount_db.deleted_at else None
        }
    except Exception:
        db.rollback() # 🪤 Thần chú bảo vệ Database khỏi rác dữ liệu khi nghẽn mạch
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="Hệ thống xảy ra sự cố trong quá trình xóa dữ liệu"
        )
