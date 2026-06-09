# MyProgWiki (Tech Memo)

Python(Flask)とPostgreSQLを使用して構築された、プログラミングのコードスニペットや技術メモを管理するためのシンプルなWebアプリケーションです。

## 主な機能 (Features)

- **追加 (Add)**: タイトル、内容（コード）、言語、タグを指定してスニペットを保存できます。
- **検索 (Search)**: キーワードを使って、保存したスニペットを検索できます（タイトル、内容、言語、タグから部分一致検索）。
- **編集 (Edit/Update)**: 保存済みのスニペットの内容を後から修正できます。
- **削除 (Delete)**: 不要になったスニペットを削除できます。

## 使用技術 (Tech Stack)

- **バックエンド**: Python 3, Flask
- **データベース**: PostgreSQL (`psycopg2`)
- **フロントエンド**: HTML/CSS (Jinja2 テンプレートエンジン)

## 環境構築・実行手順 (Setup and Run)

### 1. 前提条件

- Python 3.x がインストールされていること
- PostgreSQL がインストールされ、起動していること

### 2. データベースのセットアップ

PostgreSQLで `tech_memo_db` という名前のデータベースを作成してください。
（※デフォルトでは `localhost` で、ユーザー名 `yutop` を用いてパスワードなしで接続する設定になっています）

```sql
-- データベースの作成
CREATE DATABASE tech_memo_db;
```

作成したデータベース内に、以下の構造の `snippets` テーブルを作成してください。

```sql
CREATE TABLE snippets (
    id SERIAL PRIMARY KEY,
    title VARCHAR(255),
    content TEXT,
    language VARCHAR(50),
    tag VARCHAR(50),
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);
```

### 3. ライブラリのインストール

プロジェクト内の仮想環境 (`.venv`) を有効化し、必要なパッケージをインストールします。

```bash
# 仮想環境の有効化 (Mac/Linux)
source .venv/bin/activate

# パッケージのインストール
pip install flask psycopg2
```

### 4. アプリケーションの起動

以下のコマンドを実行して、Flaskのローカル開発サーバーを起動します。

```bash
python app.py
```

起動後、ブラウザで `http://127.0.0.1:5000/` にアクセスするとアプリケーションを利用できます。
