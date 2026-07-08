from fastapi import FastAPI, Depends, HTTPException, status
from sqlalchemy.orm import Session
from database import Base, Engine, get_db
from models import DiscountModel
import service as sv


app = FastAPI()


Base.metadata.create_all(bind=Engine)


# thiếp lập API ROUTE

@app.delete("/discounts/{discount_id}", tags=["QLGG"], status_code=status.HTTP_200_OK)
def delete_discount_route(discount_id: int, db: Session = Depends(get_db)):

    result = sv.delete_discount_service(db=db, discount_id=discount_id)

    if not result:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Mã giảm giá không tồn tại hoặc đã bị xóa trước đó"
        )

    return {
        "message": "Xóa mã giảm giá thành công",
        "data": result
    }
