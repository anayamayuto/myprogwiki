from flask import Flask, render_template, request, redirect, url_for
import psycopg2
from psycopg2.extras import RealDictCursor

app = Flask(__name__)

# DB接続用の関数
def get_db_connection():
    # パスワードなし・ユーザー名yutopで接続
    conn = psycopg2.connect(
        host="localhost",
        database="tech_memo_db",
        user="yutop"
    )
    return conn

@app.route('/')
def index():
    conn = get_db_connection()
    cur = conn.cursor(cursor_factory=RealDictCursor)
    
    # テーブルから全データを取得
    cur.execute('SELECT * FROM snippets ORDER BY created_at DESC;')
    snippets = cur.fetchall()
    
    cur.close()
    conn.close()
    
    # 取得したデータをHTML（templates/index.html）に渡す
    return render_template('index.html', snippets=snippets)

@app.route('/add', methods=['POST'])
def add_snippet():
    # 1. フォームから送られてきたデータをキャッチする
    title = request.form.get('title')
    content = request.form.get('content')
    language = request.form.get('language')
    tag = request.form.get('tag')

    # 2. データベースに接続
    conn = get_db_connection()
    cur = conn.cursor()

    # 3. SQLを実行してデータを保存
    # %s を使うことで、安全にデータを流し込める（SQLインジェクション対策）
    cur.execute(
        'INSERT INTO snippets (title, content, language, tag) VALUES (%s, %s, %s, %s)',
        (title, content, language, tag)
    )

    # 4. 保存を確定（コミット）させて、接続を閉じる
    conn.commit()
    cur.close()
    conn.close()

    # 5. 完了したら、トップ画面（一覧）に戻る
    return redirect(url_for('index'))

if __name__ == '__main__':
    app.run(debug=True)