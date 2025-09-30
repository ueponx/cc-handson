import sys
from pathlib import Path

# プロジェクトルートをsys.pathに追加
sys.path.insert(0, str(Path(__file__).parent.parent))

import pytest
from main import add, subtract, multiply, divide


class TestArithmeticOperations:
    """四則演算関数のテストクラス"""

    def test_add(self):
        """加算のテスト"""
        assert add(2, 3) == 5
        assert add(-1, 1) == 0
        assert add(0, 0) == 0
        assert add(1.5, 2.5) == 4.0

    def test_subtract(self):
        """減算のテスト"""
        assert subtract(5, 3) == 2
        assert subtract(0, 5) == -5
        assert subtract(10, 10) == 0
        assert subtract(5.5, 2.5) == 3.0

    def test_multiply(self):
        """乗算のテスト"""
        assert multiply(2, 3) == 6
        assert multiply(-2, 3) == -6
        assert multiply(0, 100) == 0
        assert multiply(2.5, 4) == 10.0

    def test_divide(self):
        """除算のテスト"""
        assert divide(6, 2) == 3
        assert divide(5, 2) == 2.5
        assert divide(-10, 2) == -5
        assert divide(7.5, 2.5) == 3.0

    def test_divide_by_zero(self):
        """0除算のエラーテスト"""
        with pytest.raises(ValueError, match="0で除算することはできません"):
            divide(10, 0)