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

@app.route('/delete/<int:id>', methods=['POST'])
def delete_snippet(id):
    conn = get_db_connection()
    cur = conn.cursor()
    
    # IDを指定して削除
    cur.execute('DELETE FROM snippets WHERE id = %s', (id,))
    
    conn.commit()
    cur.close()
    conn.close()
    
    return redirect(url_for('index'))

# 1. 編集画面を表示する（GET）
@app.route('/edit/<int:id>')
def edit_snippet(id):
    conn = get_db_connection()
    cur = conn.cursor(cursor_factory=RealDictCursor)
    cur.execute('SELECT * FROM snippets WHERE id = %s', (id,))
    snippet = cur.fetchone()
    cur.close()
    conn.close()
    # データを edit.html に渡す
    return render_template('edit.html', s=snippet)

# 2. データを更新する（POST）
@app.route('/update/<int:id>', methods=['POST'])
def update_snippet(id):
    title = request.form.get('title')
    content = request.form.get('content')
    language = request.form.get('language')
    tag = request.form.get('tag')

    conn = get_db_connection()
    cur = conn.cursor()
    # UPDATE文で、指定したIDのデータを書き換える
    cur.execute(
        'UPDATE snippets SET title=%s, content=%s, language=%s, tag=%s WHERE id=%s',
        (title, content, language, tag, id)
    )
    conn.commit()
    cur.close()
    conn.close()
    return redirect(url_for('index'))

if __name__ == '__main__':
    app.run(debug=True)