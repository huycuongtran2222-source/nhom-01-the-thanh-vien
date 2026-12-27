def gioi_thieu_hang_the():
    """Hiển thị phí và mức giảm: hạng A 200.000 đồng/năm, giảm 25%; hạng B 100.000 đồng/năm, giảm 10%.

    Args:
        None.

    Returns:
        None.
    """
    print("Hạng A: phí 200.000 đồng/năm, giảm 25%")
    print("Hạng B: phí 100.000 đồng/năm, giảm 10%")

def chon_hang_the():
    """Nhận thông tin người dùng nhập lựa chọn hạng thẻ thành viên.

    Args:
        None.

    Returns:
        Hạng thẻ thành viên người dùng nhập vào.
    """
    hang = input("Nhập hạng thẻ thành viên A hoặc B: ").strip().upper()
    return hang

def chon_hang_the():
    """Nhận thông tin người dùng nhập lựa chọn hạng thẻ thành viên.

    Args:
        None.

    Returns:
        Hạng thẻ thành viên người dùng nhập vào.
    """
    hang = input("Nhập hạng thẻ thành viên A hoặc B: ").strip().upper()
    return hang

hoa_don_truoc = float(input("Nhập tổng hóa đơn trước khi giảm: "))
gioi_thieu_hang_the()
hang = chon_hang_the()

hoa_don_sau = hoa_don_sau_khi_ap_dung_the(hoa_don_truoc, hang)

print(f"Hạng thẻ thành viên: {hang}")
print(f"Tổng hóa đơn sau khi áp dụng thẻ: {hoa_don_sau:,.0f} đồng")
