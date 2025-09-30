# 作業ログ

## 2025-09-30

### 実装した機能

#### 1. 四則演算機能 (main.py)
- `add(a, b)`: 加算処理
- `subtract(a, b)`: 減算処理
- `multiply(a, b)`: 乗算処理
- `divide(a, b)`: 除算処理（ゼロ除算エラー処理付き）
- `main()`: 四則演算のデモ実行

各関数は型ヒント付きで実装し、ゼロ除算時は`ValueError`を送出する仕様。

#### 2. CSV読み込み機能 (src/utils.py)
- `load_csv(file_path)`: CSVファイルをpandas DataFrameとして読み込む
- Google styleのDocstring付き
- `FileNotFoundError`と`pd.errors.ParserError`の例外処理を明記
- `pathlib.Path`による型安全なパス処理

### コミット履歴
```
d0b8804 feat: 四則演算機能とCSV読み込み機能を実装
```

### 技術仕様
- Python 3.12
- 依存ライブラリ: pandas
- 型ヒント完備
- エラーハンドリング実装済み