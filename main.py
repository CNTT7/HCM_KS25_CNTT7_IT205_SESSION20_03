"""
HỆ THỐNG QUẢN LÝ GIẢI ĐẤU RIKKEI ESPORTS
Thiết kế theo chuẩn PEP 8, bẫy lỗi chặt chẽ và ghi log hệ thống.
"""

import logging
import sys

# Cấu hình logging ghi ra file tournament_app.log theo đúng định dạng yêu cầu
logging.basicConfig(
    filename='system_activity.log',
    level=logging.INFO,
    format="[%(asctime)s] - [%(levelname)s] - %(message)s",
    datefmt="%Y-%m-%d %H:%M:%S",
    handlers=[
        logging.FileHandler("tournament_app.log", encoding="utf-8"),
        logging.StreamHandler(sys.stdout)  # Để hiển thị log trực tiếp ra console khi chạy
    ]
)

# Tắt StreamHandler mặc định của logging nếu chỉ muốn hiển thị menu sạch trên Console.
# Ở đây giữ lại để bạn dễ quan sát tiến trình log phát sinh theo yêu cầu nghiệp vụ.

# Dữ liệu mẫu ban đầu
matches_data = [
    {
        "match_id": "M01",
        "team_a": "T1",
        "team_b": "GenG",
        "score_a": 2,
        "score_b": 1,
        "status": "Completed"
    },
    {
        "match_id": "M02",
        "team_a": "JDG",
        "team_b": "BLG",
        "score_a": 0,
        "score_b": 0,
        "status": "Pending"
    }
]


def display_matches(match_list: list) -> None:
    """
    Hiển thị lịch thi đấu và kết quả các trận đấu dưới dạng cột rõ ràng.
    
    Args:
        match_list (list): Danh sách các dictionary chứa thông tin trận đấu.
    """
    logging.info("User viewed the match list.")
    
    if not match_list:
        print("\nHiện chưa có trận đấu nào trong hệ thống.")
        return

    print("\n--- LỊCH THI ĐẤU & KẾT QUẢ ---")
    print(f"{'Mã trận':<10} | {'Đội A':<15} | {'Đội B':<15} | {'Tỷ số':<7} | Trạng thái")
    print("-" * 70)
    
    for match in match_list:
        try:
            # Phòng hờ bẫy lỗi dữ liệu rỗng / thiếu key từ API (Bẫy 3)
            match_id = match["match_id"]
            team_a = match["team_a"]
            team_b = match["team_b"]
            score_a = match.get("score_a", 0)
            score_b = match.get("score_b", 0)
            status = match["status"]
            
            score_str = f"{score_a}-{score_b}"
            print(f"{match_id:<10} | {team_a:<15} | {team_b:<15} | {score_str:<7} | {status}")
        except KeyError as e:
            logging.error(f"Dữ liệu trận đấu bị thiếu key cấu trúc: {str(e)}")
            print(f"[Lỗi]: Bản ghi trận đấu lỗi cấu trúc không thể hiển thị.")


def add_match(match_list: list) -> None:
    """
    Thêm một trận đấu mới vào hệ thống với các điều kiện kiểm tra nghiêm ngặt.
    
    Args:
        match_list (list): Danh sách các trận đấu hiện tại.
    """
    print("\n--- THÊM TRẬN ĐẤU MỚI ---")
    match_id = input("Nhập mã trận đấu: ").strip()
    
    if not match_id:
        print("Mã trận đấu không được để trống.")
        logging.warning("User tried to add a match with empty match ID.")
        return

    # Kiểm tra trùng mã trận đấu
    for match in match_list:
        if match.get("match_id") == match_id:
            print(f"Lỗi: Mã trận đấu {match_id} đã tồn tại.")
            logging.warning(f"Match ID {match_id} already exists.")
            return

    team_a = input("Nhập tên Đội A: ").strip()
    if not team_a:
        print("Tên đội không được để trống.")
        logging.warning("User tried to add a match with empty team name.")
        return

    team_b = input("Nhập tên Đội B: ").strip()
    if not team_b:
        print("Tên đội không được để trống.")
        logging.warning("User tried to add a match with empty team name.")
        return

    # Thêm trận đấu mới hợp lệ ở trạng thái Pending ban đầu
    new_match = {
        "match_id": match_id,
        "team_a": team_a,
        "team_b": team_b,
        "score_a": 0,
        "score_b": 0,
        "status": "Pending"
    }
    match_list.append(new_match)
    print(f"\nThành công: Đã thêm trận đấu {match_id}.")
    logging.info(f"Match {match_id} added successfully")


def get_valid_score(team_label: str) -> int:
    """
    Hàm bổ trợ để nhập và ép kiểu điểm số, bẫy lỗi ValueError và số âm.
    
    Args:
        team_label (str): Nhãn hiển thị tên đội cần nhập.
    Returns:
        int: Điểm số hợp lệ >= 0.
    """
    while True:
        try:
            score_input = input(f"Nhập điểm {team_label}: ").strip()
            score = int(score_input)
            if score < 0:
                print("Điểm số phải lớn hơn hoặc bằng 0.")
                logging.error(f"Negative score input detected: {score}")
                continue
            return score
        except ValueError as e:
            print("Điểm số phải là số nguyên. Vui lòng nhập lại.")
            logging.error(f"Invalid score input. Error: invalid literal for int() with base 10: '{score_input}'")


def update_score(match_list: list) -> None:
    """
    Cập nhật tỷ số cho một trận đấu có sẵn dựa vào match_id.
    
    Args:
        match_list (list): Danh sách các trận đấu.
    """
    print("\n--- CẬP NHẬT TỶ SỐ TRẬN ĐẤU ---")
    match_id = input("Nhập mã trận đấu cần cập nhật: ").strip()
    
    target_match = None
    for match in match_list:
        if match.get("match_id") == match_id:
            target_match = match
            break
            
    if not target_match:
        print(f"Không tìm thấy trận đấu mang mã {match_id}.")
        logging.warning(f"User tried to update non-existing match {match_id}")
        return

    print(f"\nTrận đấu: {target_match['team_a']} vs {target_match['team_b']} ({target_match['status']})")
    
    # Bẫy lỗi nhập số nguyên/số âm thông qua hàm helper
    score_a = get_valid_score(f"Đội A ({target_match['team_a']})")
    score_b = get_valid_score(f"Đội B ({target_match['team_b']})")
    
    # Giải quyết bẫy logic ẩn tỷ số 0-0 (Bẫy 1)
    is_completed = True
    if score_a == 0 and score_b == 0:
        confirm = input("Tỷ số đang là 0-0. Trọng tài có xác nhận trận đã hoàn thành không? (y/n): ").strip().lower()
        if confirm != 'y':
            is_completed = False

    # Ghi nhận thay đổi
    target_match["score_a"] = score_a
    target_match["score_b"] = score_b
    target_match["status"] = "Completed" if is_completed else "Pending"
    
    print(f"\nThành công: Đã cập nhật tỷ số trận đấu {match_id}.")
    logging.info(f"Match {match_id} score updated successfully")


def determine_winner(match: dict) -> str:
    """
    Hàm phụ trợ (Helper Function) nhận diện kết quả chung cuộc của một trận đấu.
    
    Args:
        match (dict): Dictionary thông tin của một trận đấu cụ thể.
    Returns:
        str: Tên đội thắng, hoặc "Draw" (Hòa), hoặc "Not Started" (Chưa bắt đầu).
    """
    if match.get("status") == "Pending":
        return "Not Started"
    
    score_a = match.get("score_a", 0)
    score_b = match.get("score_b", 0)
    
    if score_a > score_b:
        return match.get("team_a", "Unknown")
    elif score_b > score_a:
        return match.get("team_b", "Unknown")
    else:
        return "Draw"


def generate_report(match_list: list) -> None:
    """
    Duyệt danh sách, xuất thống kê các trận đã hoàn thành và đội chiến thắng.
    
    Args:
        match_list (list): Danh sách các trận đấu.
    """
    print("\n--- BÁO CÁO THỐNG KÊ GIẢI ĐẤU ---")
    completed_count = 0
    
    for match in match_list:
        if match.get("status") == "Completed":
            winner = determine_winner(match)
            print(f"{match['match_id']}: {match['team_a']} {match['score_a']}-{match['score_b']} {match['team_b']} | Kết quả: {winner}")
            completed_count += 1
            
    if completed_count == 0:
        print("Chưa có trận đấu nào hoàn thành.")
        
    print(f"\nTổng số trận đã hoàn thành: {completed_count}")
    logging.info("User generated tournament report.")


def main():
    """
    Hàm điều hướng luồng chính ứng dụng (Menu chính).
    """
    while True:
        print("\n===== HỆ THỐNG QUẢN LÝ GIẢI ĐẤU RIKKEI ESPORTS =====")
        print("1. Hiển thị lịch thi đấu & Kết quả")
        print("2. Thêm trận đấu mới")
        print("3. Cập nhật tỷ số trận đấu")
        print("4. Báo cáo thống kê")
        print("5. Thoát chương trình")
        print("==================================================")
        
        choice = input("Chọn chức năng (1-5): ").strip()
        
        if choice == "1":
            display_matches(matches_data)
        elif choice == "2":
            add_match(matches_data)
        elif choice == "3":
            update_score(matches_data)
        elif choice == "4":
            generate_report(matches_data)
        elif choice == "5":
            print("Đang đóng hệ thống... Tạm biệt!")
            logging.info("System closed and exited.")
            break
        else:
            # Bẫy dữ liệu menu nằm ngoài phạm vi 1-5 (Bẫy 2)
            print("Lựa chọn không hợp lệ! Vui lòng chọn lại từ 1 đến 5.")
            logging.warning("Invalid menu choice selected.")


if __name__ == "__main__":
    main()