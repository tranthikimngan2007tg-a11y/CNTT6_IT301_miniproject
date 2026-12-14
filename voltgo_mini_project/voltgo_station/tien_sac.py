"""Phần 2 (AI-1): tính tiền sạc theo bậc, bằng đệ quy."""

# Mỗi bậc: (số kWh của bậc, đơn giá đồng/kWh); bậc cuối không giới hạn (None).
BANG_GIA = [(10, 3500), (20, 4000), (None, 4500)]


def tien_sac(kwh, bang_gia=BANG_GIA):
    """Tiền sạc kwh (số nguyên >= 0) theo bảng giá bậc thang, tính bằng đệ quy trên bang_gia.
    Không dùng for, while, comprehension, sum(), map(), reduce().
    Ví dụ: tien_sac(35) = 10*3500 + 20*4000 + 5*4500 = 137500; tien_sac(0) = 0."""
    if isinstance(kwh, bool) or not isinstance(kwh, int) or kwh < 0:
        raise ValueError("kWh phải là số nguyên không âm")
    if kwh == 0:
        return 0
    if not bang_gia:
        raise ValueError("Bảng giá không hợp lệ")

    gioi_han, don_gia = bang_gia[0]
    if gioi_han is None:
        return kwh * don_gia

    # Tách phần thuộc bậc hiện tại khỏi phần còn lại rồi đệ quy sang bậc kế.
    dung_trong_bac = min(kwh, gioi_han)
    phan_con_lai = kwh - dung_trong_bac
    tien_bac_nay = dung_trong_bac * don_gia
    if phan_con_lai == 0:
        return tien_bac_nay
    return tien_bac_nay + tien_sac(phan_con_lai, bang_gia[1:])


def dinh_dang_tien(so_tien):
    """Có sẵn. 137500 -> "137.500đ"."""
    return f"{so_tien:,}".replace(",", ".") + "đ"
