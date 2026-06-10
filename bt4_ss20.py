import logging

logging.basicConfig(
    filename='roster_app.log',
    level=logging.INFO,
    format='[%(asctime)s] - [%(levelname)s] - %(message)s',
    datefmt='%Y-%m-%d %H:%M:%S'
)

roster = [
    {"player_id": "P01", "name": "Faker", "role": "Mid Lane", "salary": 5000.0, "status": "Active"},
    {"player_id": "P02", "name": "Oner", "role": "Jungle", "salary": 3500.0, "status": "Active"},
    {"player_id": "P03", "name": "Ruler", "role": "ADC", "salary": 6000.0, "status": "Benched"}
]

def calculate_actual_pay(player_dict: dict) -> float:
    salary = player_dict["salary"]
    status = player_dict["status"]
    
    if status == "Benched":
        return salary * 0.5
    return salary

def get_valid_salary(prompt: str) -> float:
    while True:
        try:
            salary = float(input(prompt).strip())
            if salary <= 0:
                print("Lỗi: Lương phải là số dương. Vui lòng nhập lại.")
                continue
            return salary
        except ValueError:
            print("Lỗi: Lương phải là số. Vui lòng nhập lại.")

def run_tests_with_logging():
    print("\n--- ĐANG CHẠY KIỂM THỬ TỰ ĐỘNG ---")
    logging.info("--- STARTING UNIT TESTS FOR calculate_actual_pay() ---")
    
    player_active = {"player_id": "TEST1", "name": "Active Player", "status": "Active", "salary": 10000.0}
    pay_1 = calculate_actual_pay(player_active)
    if pay_1 == 10000.0:
        print("Test Case 1 (Active Player): THÀNH CÔNG")
        logging.info("Test Case 1 (Active Player): PASSED. Expected 10000.0, Got 10000.0")
    else:
        print("Test Case 1 (Active Player): THẤT BẠI")
        logging.error(f"Test Case 1 (Active Player): FAILED. Expected 10000.0, Got {pay_1}")

    player_benched = {"player_id": "TEST2", "name": "Benched Player", "status": "Benched", "salary": 8000.0}
    pay_2 = calculate_actual_pay(player_benched)
    if pay_2 == 4000.0:
        print("Test Case 2 (Benched Player): THÀNH CÔNG")
        logging.info("Test Case 2 (Benched Player): PASSED. Expected 4000.0, Got 4000.0")
    else:
        print("Test Case 2 (Benched Player): THẤT BẠI")
        logging.error(f"Test Case 2 (Benched Player): FAILED. Expected 4000.0, Got {pay_2}")
        
    print("=> Hoàn tất kiểm thử! Bạn có thể mở file 'roster_app.log' để xem chi tiết.")
    logging.info("--- END OF UNIT TESTS ---")

def display_roster(roster_list: list):
    logging.info("Coach viewed the team roster.")
    
    if not roster_list:
        print("\nĐội hình hiện đang trống.")
        return
        
    print("\n--- ĐỘI HÌNH RIKKEI ESPORTS ---")
    print(f"{'ID':<8} | {'Tên tuyển thủ':<20} | {'Vị trí':<15} | {'Lương':<12} | {'Trạng thái'}")
    print("-" * 80)
    
    for player in roster_list:
        try:
            status = player["status"]
        except KeyError:
            status = "Unknown"
            logging.error(f"Missing 'status' key for player ID: {player.get('player_id', 'Unknown')}")
            
        display_name = f"{player['name']} [DỰ BỊ]" if status == "Benched" else player['name']
        print(f"{player['player_id']:<8} | {display_name:<20} | {player['role']:<15} | {player['salary']:<12,.1f} | {status}")

def sign_player(roster_list: list):
    print("\n--- CHIÊU MỘ TUYỂN THỦ MỚI ---")
    player_id = input("Nhập mã tuyển thủ: ").strip().upper()
    
    for player in roster_list:
        if player["player_id"] == player_id:
            print(f"\nLỗi: Mã tuyển thủ {player_id} đã tồn tại.")
            logging.warning(f"Failed to sign player - Duplicate player ID {player_id}")
            return
            
    name = input("Nhập tên tuyển thủ: ").strip().title()
    role = input("Nhập vị trí thi đấu: ").strip().title()
    
    try:
        salary = get_valid_salary("Nhập mức lương hàng tháng: ")
    except Exception as e:
        logging.warning(f"Failed to sign player - Unexpected error: {e}")
        return 
        
    new_player = {
        "player_id": player_id,
        "name": name,
        "role": role,
        "salary": salary,
        "status": "Active"
    }
    roster_list.append(new_player)
    
    print(f"\nThành công: Đã chiêu mộ tuyển thủ {name}.")
    logging.info(f"Signed new player {name} with salary {salary}")

def update_player_status(roster_list: list):
    print("\n--- CẬP NHẬT LƯƠNG & TRẠNG THÁI THI ĐẤU ---")
    player_id = input("Nhập mã tuyển thủ cần cập nhật: ").strip().upper()
    
    target_player = next((p for p in roster_list if p["player_id"] == player_id), None)
            
    if not target_player:
        print(f"\nLỗi: Không tìm thấy tuyển thủ mang mã {player_id}.")
        logging.warning(f"Failed to update player - Player ID {player_id} not found")
        return
        
    print(f"\nTuyển thủ: {target_player['name']} | Vị trí: {target_player['role']}")
    print(f"Lương hiện tại: {target_player['salary']:,.1f} | Trạng thái hiện tại: {target_player['status']}")
    
    print("\nBạn muốn cập nhật:\n1. Cập nhật lương\n2. Cập nhật trạng thái thi đấu")
    choice = input("Chọn chức năng cập nhật (1-2): ").strip()
    
    match choice:
        case '1':
            old_salary = target_player['salary']
            new_salary = get_valid_salary("Nhập mức lương mới: ")
            target_player['salary'] = new_salary
            print(f"\nThành công: Đã cập nhật lương cho tuyển thủ {player_id}.")
            logging.info(f"Updated player {player_id} salary from {old_salary} to {new_salary}")
            
        case '2':
            print("\nChọn trạng thái mới:\n1. Active\n2. Benched")
            status_choice = input("Nhập lựa chọn trạng thái (1-2): ").strip()
            if status_choice == '1':
                target_player['status'] = "Active"
            elif status_choice == '2':
                target_player['status'] = "Benched"
            else:
                print("Lựa chọn không hợp lệ. Đã hủy cập nhật.")
                return
                
            print(f"\nThành công: Đã cập nhật trạng thái cho tuyển thủ {player_id}.")
            logging.info(f"Updated player {player_id} status to {target_player['status']}")
            
        case _:
            print("Lựa chọn không hợp lệ.")

def generate_payroll_report(roster_list: list):
    print("\n--- BÁO CÁO QUỸ LƯƠNG HÀNG THÁNG ---")
    
    if not roster_list:
        print("Đội hình hiện đang trống. Tổng quỹ lương: 0.0")
        logging.info("Generated monthly payroll report. Total: 0.0")
        return
        
    print(f"{'ID':<8} | {'Tên tuyển thủ':<15} | {'Trạng thái':<10} | {'Lương gốc':<12} | {'Lương thực nhận'}")
    print("-" * 80)
    
    total_payroll = 0.0
    has_error = False
    
    for player in roster_list:
        try:
            actual_pay = calculate_actual_pay(player)
            total_payroll += actual_pay
            print(f"{player['player_id']:<8} | {player['name']:<15} | {player['status']:<10} | {player['salary']:<12,.1f} | {actual_pay:,.1f}")
        except KeyError as e:
            print(f"Lỗi: Một tuyển thủ đang bị thiếu dữ liệu ({e}).")
            logging.error(f"Missing key while generating payroll report: {e}")
            has_error = True
            break 
            
    print("-" * 80)
    if not has_error:
        print(f"Tổng quỹ lương hàng tháng: {total_payroll:,.1f}")
        logging.info(f"Generated monthly payroll report. Total: {total_payroll}")
    else:
        print("Tổng quỹ lương hàng tháng: 0.0")

def main():
    while True:
        chon = input("""
===== HỆ THỐNG QUẢN LÝ ĐỘI HÌNH RIKKEI ESPORTS =====
0. Chạy kiểm thử tự động (Test bằng Logging)
1. Xem đội hình thi đấu hiện tại
2. Chiêu mộ tuyển thủ mới
3. Cập nhật lương & Trạng thái thi đấu
4. Báo cáo quỹ lương hàng tháng
5. Thoát hệ thống
Chọn chức năng (0-5): """).strip()
        
        match chon:
            case '0':
                run_tests_with_logging()
            case '1':
                display_roster(roster)
            case '2':
                sign_player(roster)
            case '3':
                update_player_status(roster)
            case '4':
                generate_payroll_report(roster)
            case '5':
                logging.info("System shutting down.")
                print("\nĐã thoát hệ thống. Tạm biệt!")
                break
            case _:
                print("\nLỗi: Lựa chọn không hợp lệ. Vui lòng nhập từ 0 đến 5.")
                logging.warning("Invalid menu choice selected.")

if __name__ == "__main__":
    main()