from flask import Flask, jsonify, request, send_from_directory
from database import init_db, get_all_memos, get_memo, create_memo, update_memo, delete_memo

app = Flask(__name__)
app.json.ensure_ascii = False
app.json.sort_keys = False

# アプリ起動時にDBを初期化
init_db()

@app.route("/")
def index():
    return send_from_directory("static", "index.html")

# メモ一覧取得
@app.route("/api/memos", methods=["GET"])
def api_get_memos():
    memos = get_all_memos()
    return jsonify(memos)

# メモ新規作成
@app.route("/api/memos", methods=["POST"])
def api_create_memo():
    data = request.get_json()
    if not data:
        return jsonify({"error": "リクエストボディが空です"}), 400
    
    title = data.get("title")
    body = data.get("body")

    if not title or not body:
        return jsonify({"error": "title と body は必須です"}), 400

    memo_id = create_memo(title, body)
    memo = get_memo(memo_id)
    return jsonify(memo), 201

# メモ詳細取得
@app.route("/api/memos/<int:id>", methods=["GET"])    
def api_get_memo(id):
    memo = get_memo(id)
    if not memo:
        return jsonify({"error": "メモが見つかりません"}), 404
    return jsonify(memo)

# メモ更新
@app.route("/api/memos/<int:id>", methods=["PUT"])
def api_update_memo(id):
    memo = get_memo(id)
    if not memo:
        return jsonify({"error": "メモが見つかりません"}), 404

    data = request.get_json()
    if not data:
        return jsonify({"error": "リクエストボディが空です"}), 400
    
    title = data.get("title")
    body = data.get("body")

    if not title or not body:
        return jsonify({"error": "title と body は必須です"}), 400

    update_memo(id, title, body)
    updated_memo = get_memo(id)
    return jsonify(updated_memo)

# メモ削除
@app.route("/api/memos/<int:id>", methods=["DELETE"])
def api_delete_memo(id):
    """指定されたIDのメモを削除する"""
    memo = get_memo(id)
    if not memo:
        return jsonify({"error": "メモが見つかりません"}), 404

    delete_memo(id)
    return jsonify({"message": f"メモ (ID:{id}) を削除しました"})

# app.pyを実行する
if __name__ == "__main__":
    app.run(debug=True)