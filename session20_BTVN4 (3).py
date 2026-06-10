import logging
logging.basicConfig(
    filename="roster_app.log",
    level=logging.INFO,
    format="[%(asctime)s] - [%(levelname)s] - %(message)s"
)
roster = [
    {
        "player_id": "P01",
        "name": "Faker",
        "role": "Mid Lane",
        "salary": 5000.0,
        "status": "Active"
    },
    {
        "player_id": "P02",
        "name": "Oner",
        "role": "Jungle",
        "salary": 3500.0,
        "status": "Active"
    },
    {
        "player_id": "P03",
        "name": "Ruler",
        "role": "ADC",
        "salary": 6000.0,
        "status": "Benched"
    }
]
def show_menu():
    print("HỆ THỐNG QUẢN LÝ ĐỘI HÌNH RIKKEI ESPORTS")
    print("1. Xem đội hình thi đấu hiện tại")
    print("2. Chiêu mộ tuyển thủ mới")
    print("3. Cập nhật lương & Trạng thái thi đấu")
    print("4. Báo cáo quỹ lương hàng tháng")
    print("5. Thoát hệ thống")
def find_player_by_id(roster_list, player_id):
    for player in roster_list:
        if player["player_id"].upper() == player_id.upper():
            return player
    return None
def display_roster(roster_list):
    logging.info("Coach viewed the team roster.")
    print("\n--- ĐỘI HÌNH RIKKEI ESPORTS ---")
    if not roster_list:
        print("Đội hình hiện đang trống.")
        return
    print(f"{'ID':<10} | {'Tên tuyển thủ':<20} | {'Vị trí':<15} | {'Lương':<12} | {'Trạng thái'}")
    print("-" * 85)
    for player in roster_list:
        name = player["name"]
        if player["status"] == "Benched":
            name += " [DỰ BỊ]"
        print(
            f"{player['player_id']:<10} | "
            f"{name:<20} | "
            f"{player['role']:<15} | "
            f"{player['salary']:<12,.1f} | "
            f"{player['status']}"
        )
def sign_player(roster_list):
    print("\n--- CHIÊU MỘ TUYỂN THỦ MỚI ---")
    player_id = input("Nhập mã tuyển thủ: ").upper()
    if find_player_by_id(roster_list, player_id):
        print(f"Lỗi: Mã tuyển thủ {player_id} đã tồn tại.")
        logging.warning(
            f"Failed to sign player - Duplicate player ID {player_id}"
        )
        return
    player_name = input("Nhập tên tuyển thủ: ").title()
    role = input("Nhập vị trí thi đấu: ").title()
    while True:
        try:
            salary = float(input("Nhập mức lương hàng tháng: "))
            if salary <= 0:
                print("Lương phải là số dương. Vui lòng nhập lại.")
                continue
            break
        except ValueError:
            print("Lương phải là số. Vui lòng nhập lại.")
            logging.warning(
                "Failed to sign player - Invalid salary input"
            )
    new_player = {
        "player_id": player_id,
        "name": player_name,
        "role": role,
        "salary": salary,
        "status": "Active"
    }
    roster_list.append(new_player)
    print(f"\nThành công: Đã chiêu mộ tuyển thủ {player_name}.")
    logging.info(
        f"Signed new player {player_name} with salary {salary}"
    )
def update_player_status(roster_list):
    print("\n--- CẬP NHẬT LƯƠNG & TRẠNG THÁI THI ĐẤU ---")
    player_id = input("Nhập mã tuyển thủ cần cập nhật: ").upper()
    player = find_player_by_id(roster_list, player_id)
    if not player:
        print(f"Không tìm thấy tuyển thủ mang mã {player_id}.")
        logging.warning(
            f"Failed to update player - Player ID {player_id} not found"
        )
        return
    print(f"\nTuyển thủ: {player['name']}")
    print(f"Vị trí: {player['role']}")
    print(f"Lương hiện tại: {player['salary']:,.1f}")
    print(f"Trạng thái hiện tại: {player['status']}")
    print("\nBạn muốn cập nhật:")
    print("1. Cập nhật lương")
    print("2. Cập nhật trạng thái thi đấu")
    choice = input("Chọn chức năng cập nhật (1-2): ")
    if choice == "1":
        while True:
            try:
                new_salary = float(input("Nhập mức lương mới: "))
                if new_salary <= 0:
                    print("Lương phải là số dương.")
                    continue
                old_salary = player["salary"]
                player["salary"] = new_salary
                print(
                    f"Thành công: Đã cập nhật lương cho tuyển thủ {player_id}."
                )
                logging.info(
                    f"Updated player {player_id} salary from "
                    f"{old_salary} to {new_salary}"
                )
                break
            except ValueError:
                print("Lương phải là số.")
    elif choice == "2":
        print("\nChọn trạng thái mới:")
        print("1. Active")
        print("2. Benched")
        status_choice = input(
            "Nhập lựa chọn trạng thái (1-2): "
        )
        if status_choice == "1":
            old_status = player["status"]
            player["status"] = "Active"
            logging.info(
                f"Updated player {player_id} status from "
                f"{old_status} to Active"
            )
            print(
                f"Thành công: Đã cập nhật trạng thái cho tuyển thủ {player_id}."
            )
        elif status_choice == "2":
            old_status = player["status"]
            player["status"] = "Benched"
            logging.info(
                f"Updated player {player_id} status from "
                f"{old_status} to Benched"
            )
            print(
                f"Thành công: Đã cập nhật trạng thái cho tuyển thủ {player_id}."
            )
        else:
            print("Lựa chọn không hợp lệ.")
    else:
        print("Lựa chọn không hợp lệ.")
def generate_payroll_report(roster_list):
    print("\n--- BÁO CÁO QUỸ LƯƠNG HÀNG THÁNG ---")
    if not roster_list:
        print("Đội hình hiện đang trống. Tổng quỹ lương: 0.0")
        return
    total_payroll = 0
    print(
        f"{'ID':<10} | {'Tên tuyển thủ':<15} | "
        f"{'Trạng thái':<10} | {'Lương gốc':<12} | "
        f"{'Lương thực nhận'}"
    )
    print("-" * 80)
    try:
        for player in roster_list:
            salary = player["salary"]
            actual_salary = (
                salary
                if player["status"] == "Active"
                else salary * 0.5
            )
            total_payroll += actual_salary
            print(
                f"{player['player_id']:<10} | "
                f"{player['name']:<15} | "
                f"{player['status']:<10} | "
                f"{salary:<12,.1f} | "
                f"{actual_salary:,.1f}"
            )
        print("-" * 80)
        print(
            f"Tổng quỹ lương hàng tháng: {total_payroll:,.1f}"
        )
        logging.info(
            f"Generated monthly payroll report. Total: {total_payroll}"
        )
    except KeyError as error:
        print("Lỗi: Một tuyển thủ đang bị thiếu dữ liệu.")
        print("-" * 80)
        print("Tổng quỹ lương hàng tháng: 0.0")
        logging.error(
            f"Missing key while generating payroll report: {error}"
        )
def main():
    while True:
        show_menu()
        choice = input("Chọn chức năng (1-5): ")
        if choice == "1":
            display_roster(roster)

        elif choice == "2":
            sign_player(roster)

        elif choice == "3":
            update_player_status(roster)

        elif choice == "4":
            generate_payroll_report(roster)

        elif choice == "5":
            logging.info("System shutdown.")
            print("Thoát hệ thống.")
            break
        else:
            print("Lựa chọn không hợp lệ.")
main()