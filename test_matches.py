"""
UNIT TEST CHO CHỨC NĂNG QUẢN LÝ GIẢI ĐẤU RIKKEI ESPORTS
Sử dụng thư viện unittest tiêu chuẩn của Python để bảo vệ logic cốt lõi.
"""

import unittest
from main import determine_winner


class TestMatchWinner(unittest.TestCase):

    def test_team_a_wins(self):
        """Test case 1: Đội A thắng (score_a = 2, score_b = 0, status = Completed)"""
        match = {
            "match_id": "M01",
            "team_a": "T1",
            "team_b": "GenG",
            "score_a": 2,
            "score_b": 0,
            "status": "Completed"
        }
        result = determine_winner(match)
        self.assertEqual(result, "T1", "Lỗi: Lẽ ra T1 phải là đội giành chiến thắng.")

    def test_match_draw(self):
        """Test case 2: Trận đấu hòa (score_a = 1, score_b = 1, status = Completed)"""
        match = {
            "match_id": "M02",
            "team_a": "JDG",
            "team_b": "BLG",
            "score_a": 1,
            "score_b": 1,
            "status": "Completed"
        }
        result = determine_winner(match)
        self.assertEqual(result, "Draw", "Lỗi: Kết quả trận đấu phải là một kết quả Hòa (Draw).")

    def test_match_pending(self):
        """Test case 3: Trận đấu chưa diễn ra (status = Pending)"""
        match = {
            "match_id": "M03",
            "team_a": "G2",
            "team_b": "FNC",
            "score_a": 0,
            "score_b": 0,
            "status": "Pending"
        }
        result = determine_winner(match)
        self.assertEqual(result, "Not Started", "Lỗi: Trận đấu chưa đá thì kết quả phải là 'Not Started'.")


if __name__ == "__main__":
    unittest.main()