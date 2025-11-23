from flask import Flask, jsonify
import time
import logging

app = Flask(__name__)

# --- Logging setup ---
logging.basicConfig(
    filename="app.log",
    level=logging.INFO,
    format="%(asctime)s %(levelname)s %(message)s"
)

# A global list that will grow forever (the memory leak)
leaky_list = []

@app.route("/")
def home():
    return jsonify({"message": "Buggy app with memory leak running"})


@app.route("/leak")
def leak():
    logging.info("Request received on /leak endpoint")

    # ------------------------------
    # MEMORY LEAK SECTION (THE BUG)
    # ------------------------------
    for _ in range(200000):
        # Allocate 1 KB 200k times = ~200 MB in one request
        leaky_list.append("X" * 1024)

    logging.warning(f"Memory leak size: {len(leaky_list)} items")

    return jsonify({
        "status": "ok",
        "allocated_items": len(leaky_list)
    })


@app.errorhandler(Exception)
def handle_exception(e):
    logging.exception("Unhandled exception occurred")
    return jsonify({"error": str(e)}), 500


if __name__ == "__main__":
    print("🚀 Server running at http://localhost:5000")
    app.run(debug=True)

