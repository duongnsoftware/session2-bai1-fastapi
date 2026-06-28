from fastapi import FastAPI

app = FastAPI()


students = [
    {"id": 1, "name": "An"},
    {"id": 2, "name": "Binh"},
    {"id": 3, "name": "Chi"}
]


@app.get("/students")
def get_students():
    return students   

# Đổi endpoint sang chuẩn RESTful
# Thay /getStudents bằng /students.
# Sử dụng HTTP method GET để lấy danh sách sinh viên.
# Đảm bảo response trả về JSON array
# Trả về list/dict trực tiếp, FastAPI sẽ tự động chuyển thành JSON.
