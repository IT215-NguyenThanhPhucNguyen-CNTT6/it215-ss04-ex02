from fastapi import FastAPI
app = FastAPI()
orders = [
    {"id": 1, "customer_name": "Nguyễn Văn An", "total": 250000, "status": "pending"},
    {"id": 2, "customer_name": "Trần Thị Bình", "total": 500000, "status": "paid"},
    {"id": 3, "customer_name": "Lê Văn Cường", "total": 150000, "status": "cancelled"},
    {"id": 4, "customer_name": "Phạm Thị Dung", "total": 320000, "status": "pending"}
]
@app.get("/orders/status/{status}")
def get_orders_by_status(status: str):
    status_storage = [o.get('status') for o in orders]
    if status.strip().lower() not in status_storage:
        return {
            "message": "Trạng thái đơn hàng không hợp lệ"
        }
    current_orders = [order for order in orders if order.get('status') == status.strip().lower()]
    return {
        "message": f"Danh sách đơn hàng có trạng thái {status.strip().upper()}",
        "data": current_orders
    }