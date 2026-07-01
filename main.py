# Input: Path Parameter: product_id, Request Body : 4 thông tin mới cần cập nhật là code, name, price, và stock
# Output thành công: Trả về thông tin sản phẩm sau khi đã sửa đổi thành công kèm mã trạng thái 200 OK.
# Output thất bại: Trả về lỗi bằng HTTPException (Mã lỗi 400 cho dữ liệu sai quy tắc, 404 cho trường hợp không tìm thấy) cùng với thông báo

# Giải pháp 1: Duyệt danh sách (List) tuần tự bằng vòng lặp
# Giải pháp 2: Chuyển đổi danh sách sang Dictionary

# so sánh
# Tiêu chí          | Giải pháp 1: Duyệt list     | Giải pháp 2: Dùng dict
# Tốc độ tìm kiếm   | Chậm hơn                    | Cực nhanh
# Bộ nhớ            | Tốn ít bộ nhớ               | Tốn thêm bộ nhớ
# Dễ hiểu           | Rất dễ hiểu                 | Khó hiểu hơn chút
# Dễ bảo trì        | Dễ                          | Phức tạp hơn
# Bối cảnh phù hợp  | Phù hợp bài tập nhỏ         | Phù hợp dự án thực tế

# Lựa chọn: Giải pháp 1

from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

app = FastAPI()

products = [
    {"id": 1, "code": "SP001", "name": "Keyboard", "price": 500000, "stock": 10},
    {"id": 2, "code": "SP002", "name": "Mouse", "price": 300000, "stock": 5}
]

class ProductUpdateInput(BaseModel):
    code: str
    name: str
    price: float
    stock: int


@app.put("/products/{product_id}")
def update_product(product_id: int, item: ProductUpdateInput):
    print("Đang yêu cầu cập nhật sản phẩm ID:", product_id)
    print("Dữ liệu mới gửi lên:", item)
    
    if item.name.strip() == "":
        raise HTTPException(status_code=400, detail="Tên sản phẩm không được rỗng")
        
    if item.price <= 0:
        raise HTTPException(status_code=400, detail="Giá bán phải lớn hơn 0")
        
    if item.stock < 0:
        raise HTTPException(status_code=400, detail="Số lượng tồn kho không được âm")


    # KIỂM TRA PRODUCT_ID CÓ TỒN TẠI KHÔNG
    current_product = None
    for p in products:
        if p["id"] == product_id:
            current_product = p
            break
            
    # Nếu chạy hết vòng lặp vẫn là None nghĩa là không tìm thấy ID sản phẩm cần sửa
    if current_product is None:
        raise HTTPException(status_code=404, detail="Product not found")


    # KIỂM TRA MÃ CODE BỊ TRÙNG VỚI SẢN PHẨM KHÁC
    for p in products:
        # Nếu mã code gửi lên trùng với 1 sản phẩm trong list, nhưng sản phẩm đó ĐANG KHÔNG PHẢI là sản phẩm mình đang sửa
        if p["code"] == item.code and p["id"] != product_id:
            raise HTTPException(status_code=400, detail="Product code already exists")


    # NẾU ĐẠT ĐỦ ĐIỀU KIỆN THÌ CẬP NHẬT DỮ LIỆU
    current_product["code"] = item.code
    current_product["name"] = item.name
    current_product["price"] = item.price
    current_product["stock"] = item.stock

    print("Cập nhật thành công sản phẩm:", current_product)
    return current_product