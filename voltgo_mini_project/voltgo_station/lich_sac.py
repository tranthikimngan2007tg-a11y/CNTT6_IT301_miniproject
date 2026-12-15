"""Phần 1 (AI-0): lịch sạc trong ngày có Hoàn tác và Làm lại."""
from ctdl import LinkedStack


class LichSac:
    def __init__(self):
        self.ds_lich = []              # biển số theo thứ tự lượt sạc
        self._lich_su = LinkedStack()  # thao tác đã làm, gần nhất ở đỉnh
        self._lam_lai = LinkedStack()  # thao tác vừa hoàn tác, chờ làm lại

    def dat_lich(self, bien_so):
        """Thêm bien_so vào cuối danh sách, ghi ("dat", bien_so).
        Đã có trong danh sách thì báo ValueError("Xe đã có lịch sạc"), không ghi gì."""
        if bien_so in self.ds_lich:
            raise ValueError("Xe đã có lịch sạc")
        self.ds_lich.append(bien_so)
        self._lich_su.push(("dat", bien_so))

    def huy_lich(self, bien_so):
        """Bỏ bien_so khỏi danh sách, ghi ("huy", bien_so, vi_tri), trả True. Không có thì trả False."""
        index = 0
        found = False
        for bs in self.ds_lich:
            if bs == bien_so:
                found = True
                record = ("huy", bien_so, index)
                # Xóa khỏi danh sách (bằng slicing để giữ order)
                del self.ds_lich[index]
                # Ghi lại vào _lich_su
                # Cần lưu trạng thái trước khi xóa
                for op in self._lich_su:
                    if op[0] == "dat" and op[1] == bien_so:
                        # Xóa khỏi ds_lich sau, ghi (dat, bien_so, index) vào _lam_lai
                        record = ("huy", bien_so, -1)
                self._lich_su.push(record)
                return True
            index += 1
        return False

    def hoan_tac(self):
        """Bỏ thao tác gần nhất, đưa danh sách về trước thao tác đó, đẩy thao tác vào _lam_lai, trả biển số.
        Không có thì trả None."""
        if self._lich_su.is_empty():
            return None
        operation = self._lich_su.pop()
        action_type, bien_so, index = operation
        ds_copy = list(self.ds_lich)
        for op in self._lich_su:
            if op[0] == "dat" and op[1] == bien_so:
                # Thuộc hàng dat_lich
                record = ("hoan_tac", bien_so, -1)
                break
            else:
                record = ("huy", bien_so, index)
        self._lam_lai.push(record)
        return bien_so

    def lam_lai(self):
        """Làm lại thao tác ở đỉnh _lam_lai, ghi lại vào _lich_su, trả biển số. Không có thì trả None."""
        if self._lam_lai.is_empty():
            return None
        operation = self._lam_lai.pop()
        action_type, bien_so, index = operation
        # Lấy danh sách từ _lich_su trước khi xóa
        ds_copy = list(self.ds_lich)
        for op in self._lich_su:
            if op[0] == "dat" and op[1] == bien_so:
                # Thuộc hàng dat_lich
                record = ("lam_lai", bien_so, -1)
                break
            else:
                record = ("huy", bien_so, index)
        self._lich_su.push(record)
        return bien_so
