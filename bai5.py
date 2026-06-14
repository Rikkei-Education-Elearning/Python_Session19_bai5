import logging

logging.basicConfig(
    filename="tournament_app.log",
    level=logging.INFO,
    format="[%(asctime)s] - [%(levelname)s] - %(message)s"
)

matches = [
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


def find_match_by_id(match_list, match_id):
    match_id = match_id.strip().upper()

    for index, match in enumerate(match_list):
        if match.get("match_id", "").upper() == match_id:
            return index

    return -1


def determine_winner(match):
    if match.get("status") == "Pending":
        return "Not Started"

    score_a = match.get("score_a", 0)
    score_b = match.get("score_b", 0)

    if score_a > score_b:
        return match.get("team_a")

    if score_b > score_a:
        return match.get("team_b")

    return "Draw"


def display_matches(match_list):
    if not match_list:
        print("Hiện chưa có trận đấu nào trong hệ thống.")
        return

    print("\n--- LỊCH THI ĐẤU & KẾT QUẢ ---")
    print(
        f"{'Mã trận':<10} | "
        f"{'Đội A':<15} | "
        f"{'Đội B':<15} | "
        f"{'Tỷ số':<8} | "
        f"Trạng thái"
    )

    print("-" * 70)

    for match in match_list:
        try:
            print(
                f"{match.get('match_id', ''):<10} | "
                f"{match.get('team_a', ''):<15} | "
                f"{match.get('team_b', ''):<15} | "
                f"{match.get('score_a', 0)}-{match.get('score_b', 0):<5} | "
                f"{match.get('status', '')}"
            )
        except KeyError as error:
            logging.error(f"Missing key: {error}")

    logging.info("User viewed the match list.")


def add_match(match_list):
    print("\n--- THÊM TRẬN ĐẤU MỚI ---")

    match_id = input("Nhập mã trận đấu: ").strip().upper()

    if not match_id:
        print("Mã trận đấu không được để trống.")
        logging.warning(
            "User tried to add a match with empty match ID."
        )
        return

    if find_match_by_id(match_list, match_id) != -1:
        print(f"Lỗi: Mã trận đấu {match_id} đã tồn tại.")
        logging.warning(
            f"Match ID {match_id} already exists."
        )
        return

    team_a = input("Nhập tên Đội A: ").strip()
    team_b = input("Nhập tên Đội B: ").strip()

    if not team_a or not team_b:
        print("Tên đội không được để trống.")
        logging.warning(
            "User tried to add a match with empty team name."
        )
        return

    match_list.append(
        {
            "match_id": match_id,
            "team_a": team_a,
            "team_b": team_b,
            "score_a": 0,
            "score_b": 0,
            "status": "Pending"
        }
    )

    print(f"Thành công: Đã thêm trận đấu {match_id}.")
    logging.info(f"Match {match_id} added successfully")


def input_score(team_name):
    while True:
        try:
            score = int(input(f"Nhập điểm {team_name}: "))

            if score < 0:
                print("Điểm số phải lớn hơn hoặc bằng 0.")
                logging.error(
                    f"Negative score input detected: {score}"
                )
                continue

            return score

        except ValueError as error:
            print(
                "Điểm số phải là số nguyên. "
                "Vui lòng nhập lại."
            )
            logging.error(
                f"Invalid score input. Error: {error}"
            )


def update_score(match_list):
    print("\n--- CẬP NHẬT TỶ SỐ TRẬN ĐẤU ---")

    match_id = input(
        "Nhập mã trận đấu cần cập nhật: "
    ).strip().upper()

    index = find_match_by_id(match_list, match_id)

    if index == -1:
        print(f"Không tìm thấy trận đấu mang mã {match_id}.")
        logging.warning(
            f"User tried to update non-existing match {match_id}"
        )
        return

    match = match_list[index]

    print(
        f"\nTrận đấu: "
        f"{match['team_a']} vs {match['team_b']} "
        f"({match['status']})"
    )

    score_a = input_score("Đội A")
    score_b = input_score("Đội B")

    status = "Completed"

    if score_a == 0 and score_b == 0:
        confirm = input(
            "Tỷ số đang là 0-0. "
            "Trọng tài có xác nhận trận đã hoàn thành không? (y/n): "
        ).lower()

        if confirm != "y":
            status = "Pending"

    match["score_a"] = score_a
    match["score_b"] = score_b
    match["status"] = status

    print(
        f"\nThành công: Đã cập nhật tỷ số trận đấu {match_id}."
    )

    logging.info(
        f"Match {match_id} score updated successfully"
    )


def generate_report(match_list):
    print("\n--- BÁO CÁO THỐNG KÊ GIẢI ĐẤU ---")

    completed = 0

    for match in match_list:
        try:
            if match.get("status") == "Completed":
                winner = determine_winner(match)

                print(
                    f"{match['match_id']}: "
                    f"{match['team_a']} "
                    f"{match['score_a']}-"
                    f"{match['score_b']} "
                    f"{match['team_b']} | "
                    f"Kết quả: {winner}"
                )

                completed += 1

        except KeyError as error:
            logging.error(
                f"Missing key in match data: {error}"
            )

    if completed == 0:
        print("Chưa có trận đấu nào hoàn thành.")

    print(f"\nTổng số trận đã hoàn thành: {completed}")

    logging.info(
        "User generated tournament report."
    )


while True:
    print("\n===== HỆ THỐNG QUẢN LÝ GIẢI ĐẤU RIKKEI ESPORTS =====")
    print("1. Hiển thị lịch thi đấu & Kết quả")
    print("2. Thêm trận đấu mới")
    print("3. Cập nhật tỷ số trận đấu")
    print("4. Báo cáo thống kê")
    print("5. Thoát chương trình")

    choice = input("Chọn chức năng (1-5): ")

    if choice == "1":
        display_matches(matches)

    elif choice == "2":
        add_match(matches)

    elif choice == "3":
        update_score(matches)

    elif choice == "4":
        generate_report(matches)

    elif choice == "5":
        logging.info("Tournament application closed.")
        print("Thoát chương trình.")
        break

    else:
        print("Lựa chọn không hợp lệ.")
        logging.warning(
            "Invalid menu choice selected"
        )