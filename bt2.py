total_points = 100
def add_reward_points(current_points, points_earned):
    new_total = current_points + points_earned
    print(f"Đã cộng thêm {points_earned} điểm.")
    return new_total
total_points = add_reward_points(total_points, 50)
print("Tổng điểm hiện tại của khách hàng:", total_points)