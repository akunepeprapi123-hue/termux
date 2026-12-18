import os
from dotenv import load_dotenv
from flask import Flask, jsonify, request
import requests
from ai_service import get_ai_response

load_dotenv()

app = Flask(__name__)


@app.route("/health", methods=["GET"])
def health_check():
    return jsonify({"success": True, "message": "Server aktif"}), 200


@app.route("/api/ai", methods=["GET"])
def proxy_ai():
    text = request.args.get("text", "")
    prompt = request.args.get("prompt", None)

    if not isinstance(text, str) or not text.strip():
        return jsonify({
            "success": False,
            "message": "Parameter 'text' wajib diisi."
        }), 400

    try:
        result = get_ai_response(text=text, prompt=prompt)

        if not result["ok"]:
            return jsonify({
                "success": False,
                "message": "Gagal mengambil respons dari API tujuan.",
                "upstream_status": result["status_code"],
                "data": result["data"]
            }), result["status_code"]

        return jsonify({
            "success": True,
            "data": result["data"]
        }), 200

    except requests.exceptions.Timeout:
        return jsonify({
            "success": False,
            "message": "Waktu permintaan ke API tujuan habis."
        }), 504
    except requests.exceptions.RequestException as err:
        return jsonify({
            "success": False,
            "message": "Terjadi kesalahan saat menghubungi API tujuan.",
            "detail": str(err)
        }), 502
    except Exception as err:
        return jsonify({
            "success": False,
            "message": "Terjadi kesalahan internal pada server.",
            "detail": str(err)
        }), 500


if __name__ == "__main__":
    port = int(os.getenv("PORT", "3000"))
    app.run(host="0.0.0.0", port=port, debug=True)
