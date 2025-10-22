from datetime import datetime
import json

def evaluate_task(task_name, deadline_time, completed_time):
    """
    Trợ lý AI quản lý thói quen và hiệu suất người dùng.
    """

    # Định dạng thời gian chuẩn (YYYY-MM-DD HH:MM)
    fmt = "%Y-%m-%d %H:%M"

    # Xử lý khi người dùng không hoàn thành (completed_time=None hoặc rỗng)
    if not completed_time:
        status = "missed"
        message = f"Bạn đã bỏ lỡ công việc '{task_name}'."
        advice = "Hãy thử chia nhỏ nhiệm vụ và đặt lời nhắc sớm hơn lần tới nhé!"
        image = "mascot_sad.png"
    else:
        # Chuyển đổi thời gian
        deadline = datetime.strptime(deadline_time, fmt)
        completed = datetime.strptime(completed_time, fmt)

        if completed <= deadline:
            status = "on_time"
            message = f"Tuyệt vời! Bạn đã hoàn thành '{task_name}' đúng hạn 🎉"
            advice = "Giữ phong độ này nhé! Bạn đang xây dựng thói quen rất tốt."
            image = "mascot_happy.png"
        else:
            status = "late"
            message = f"Bạn đã hoàn thành '{task_name}' trễ hơn dự kiến 😅"
            advice = "Hãy thử chia nhỏ nhiệm vụ và bắt đầu sớm hơn lần tới để tránh trễ."
            image = "mascot_sad.png"

    # Xuất kết quả JSON
    result = {
        "status": status,
        "message": message,
        "advice": advice,
        "image": image
    }

    return json.dumps(result, ensure_ascii=False, indent=4)