from flask import Flask, render_template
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

if __name__ == '__main__':
    app.run(debug=True)