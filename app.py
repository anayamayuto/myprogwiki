from flask import Flask, render_template

app = Flask(__name__)

@app.route('/')
def index():
    return "<h1>技術備忘録アプリ開発開始！</h1><p>メモ一覧</p>"

if __name__ == '__main__':
    app.run(debug=True)