
from flask import Flask, render_template, request

from src.analyzer import analyze_url
from src.database import (
    initialize_database,
    save_analysis,
    get_history,
    get_dashboard_stats
)

app = Flask(__name__)

initialize_database()


@app.route("/", methods=["GET", "POST"])
def home():
    result = None
    error = None

    if request.method == "POST":
        url = request.form.get("url", "").strip()

        try:
            result = analyze_url(url)
            save_analysis(result)

        except ValueError as exc:
            error = str(exc)

    stats = get_dashboard_stats()

    return render_template(
        "index.html",
        result=result,
        error=error,
        stats=stats
    )


@app.route("/history")
def history():
    records = get_history()

    return render_template(
        "history.html",
        records=records
    )


if __name__ == "__main__":
    app.run(debug=True)
