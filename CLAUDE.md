# CLAUDE.md

このファイルは、Claude Code (claude.ai/code) が本リポジトリのコードに取り組む際のガイドラインを示します。

## プロジェクト概要

cc-handson は、Claude Code のハンズオン用 Python プロジェクトです。
Python 3.12 を使用し、パッケージマネージャーとして uv を採用しています。
最小構成のアプリケーションで、numpy・pandas・requests を主な依存ライブラリとしています。

## 技術スタック

- Python >= 3.12
- uv（依存関係管理、lockfile: uv.lock）
- 使用ライブラリ: numpy, pandas, requests

## 開発環境

- 実行環境: WSL2 Ubuntu
- 仮想環境: uv venv (.venv/)
- プロジェクトルート: ~/claude-code/cc-handson/

## プロジェクト構造

```
cc-handson/
├── src/           # ソースコード
├── tests/         # テストコード
├── docs/          # ドキュメント
├── .venv/         # uv仮想環境（gitignore済み）
├── main.py        # エントリーポイント
├── pyproject.toml # プロジェクト設定
├── uv.lock        # 依存関係ロック
├── CLAUDE.md      # このファイル
└── README.md      # プロジェクト説明
``` 

## 開発ルール

1. コードスタイル: Black + Ruff を使用
2. 型ヒント必須
3. Docstring: Google style
4. テスト: pytest を使用
5. コミットメッセージ: Conventional Commits 準拠

## よく使うコマンド

### パッケージ管理

``` bash
# 依存関係の同期
uv sync

# パッケージ追加
uv add package-name
```

### 開発

``` bash
# 仮想環境のアクティベート
source .venv/bin/activate

# スクリプト実行
uv run python src/main.py

# 任意スクリプト実行
uv run python <script.py>
```

### 品質保証

``` bash
# テスト実行
uv run pytest

# リント実行
uv run ruff check .
uv run black .
```

## 重要な注意事項

- 全ての uv 操作はプロジェクトルート（~/claude-code/cc-handson/）で実行すること
- 仮想環境は .venv/ に固定し、Git管理外とする
- 機密情報は .env ファイルに記載し、Git管理から除外する
- PR は必ずテスト通過後に作成する
- ブランチ命名規則: feature/xxx, fix/xxx
