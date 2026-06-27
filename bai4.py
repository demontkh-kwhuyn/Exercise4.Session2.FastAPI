from fastapi import FastAPI

# 1. Khởi tạo ứng dụng FastAPI
app = FastAPI(title="Hệ thống quản lý kho nhà sách - Rikkei Education")

# 2. Khai báo danh sách sách (Mock data bao gồm cả bẫy dữ liệu theo đề bài)
books = [
    {"id": 1, "title": "Python Basic", "quantity": 12},
    {"id": 2, "title": "FastAPI Beginner", "quantity": 3},
    {"id": 3, "title": "Clean Code", "quantity": 5},
    {"id": 4, "title": "Database Design", "quantity": 0},
    {"id": 5, "title": "Web API Design", "quantity": 20},
    {"id": 6, "title": "Java Basic"},  # Bẫy 1: Thiếu trường quantity
    {"id": 7, "title": "Spring Boot", "quantity": -2}  # Bẫy 2: Quantity bị âm
]

# 3. Tạo endpoint GET /books/low-stock theo đúng yêu cầu
@app.get("/books/low-stock")
def get_low_stock_books():
    # Khởi tạo danh sách trống để lưu các sách sắp hết hàng hợp lệ
    low_stock_books = []
    
    # 4. Bắt đầu duyệt qua từng cuốn sách trong danh sách tổng
    for book in books:
        
        # BẪY DỮ LIỆU 1: Nếu sách bị thiếu trường 'quantity' -> bỏ qua, không để lỗi chương trình
        if "quantity" not in book:
            continue  # Bỏ qua vòng lặp này và chuyển sang cuốn sách tiếp theo
            
        # BẪY DỮ LIỆU 2: Nếu sách có 'quantity' âm -> xem là không hợp lệ và bỏ qua
        if book["quantity"] < 0:
            continue  # Bỏ qua không xử lý cuốn sách này
            
        # QUY TẮC NGHIỆP VỤ: Sách sắp hết hàng nếu số lượng từ 5 trở xuống (quantity <= 5)
        if book["quantity"] <= 5:
            low_stock_books.append(book)  # Thêm cuốn sách thỏa mãn vào danh sách kết quả
            
    # 5. Kiểm tra kết quả sau khi lọc dữ liệu
    # Trường hợp bẫy: Nếu sau khi lọc mà không có sách nào sắp hết hàng
    if not low_stock_books:
        return {
            "message": "Không có sách nào sắp hết hàng",
            "data": []
        }
        
    # Trường hợp thành công: Trả về danh sách các sách thỏa mãn điều kiện
    return {
        "message": "Danh sách sách sắp hết hàng",
        "data": low_stock_books
    }