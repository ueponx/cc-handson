import sys
from pathlib import Path
import pytest
import pandas as pd
import tempfile
import os

# プロジェクトルートをsys.pathに追加
sys.path.insert(0, str(Path(__file__).parent.parent))

from src.utils import load_csv


class TestLoadCSV:
    """load_csv関数のテストクラス"""

    @pytest.fixture
    def sample_csv(self):
        """テスト用のサンプルCSVファイルを作成"""
        with tempfile.NamedTemporaryFile(mode='w', suffix='.csv', delete=False) as f:
            f.write("name,age,city\n")
            f.write("Alice,25,Tokyo\n")
            f.write("Bob,30,Osaka\n")
            f.write("Charlie,35,Kyoto\n")
            temp_path = f.name

        yield temp_path

        # テスト後にファイルを削除
        if os.path.exists(temp_path):
            os.remove(temp_path)

    def test_load_csv_success(self, sample_csv):
        """正常にCSVファイルを読み込めることを確認"""
        df = load_csv(sample_csv)

        # DataFrameであることを確認
        assert isinstance(df, pd.DataFrame)

        # 行数と列数を確認
        assert len(df) == 3
        assert len(df.columns) == 3

        # カラム名を確認
        assert list(df.columns) == ["name", "age", "city"]

        # データの内容を確認
        assert df.iloc[0]["name"] == "Alice"
        assert df.iloc[0]["age"] == 25
        assert df.iloc[1]["name"] == "Bob"

    def test_load_csv_with_path_object(self, sample_csv):
        """Pathオブジェクトでも読み込めることを確認"""
        df = load_csv(Path(sample_csv))
        assert isinstance(df, pd.DataFrame)
        assert len(df) == 3

    def test_load_csv_file_not_found(self):
        """存在しないファイルを指定した場合にFileNotFoundErrorが発生することを確認"""
        with pytest.raises(FileNotFoundError, match="ファイルが見つかりません"):
            load_csv("nonexistent_file.csv")