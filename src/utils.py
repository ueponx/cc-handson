import pandas as pd
from pathlib import Path


def load_csv(file_path: str | Path) -> pd.DataFrame:
    """CSVファイルを読み込んでDataFrameに変換する

    Args:
        file_path: 読み込むCSVファイルのパス

    Returns:
        pd.DataFrame: 読み込んだデータフレーム

    Raises:
        FileNotFoundError: ファイルが存在しない場合
        pd.errors.ParserError: CSVのパースに失敗した場合
    """
    file_path = Path(file_path)

    if not file_path.exists():
        raise FileNotFoundError(f"ファイルが見つかりません: {file_path}")

    return pd.read_csv(file_path)