def tinh_tien_sau_giam(hang, tong_tien):
    """
    Tinh so tien khach phai tra sau khi giam gia.

    Args:
        hang: Hang the A hoac B.
        tong_tien: Tong tien hoa don.

    Returns:
        So tien sau khi giam gia.
    """
    if hang == "A":
        return tong_tien * 0.75
    elif hang == "B":
        return tong_tien * 0.90
    else:
        return None
