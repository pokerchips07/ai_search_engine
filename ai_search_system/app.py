from flask import Flask, render_template, request, redirect
from pathlib import Path
from core.ingest import ingest_file
from core.scraper import scrape_url
from core.search import search
from core.storage import init_db

app = Flask(__name__)
UPLOADS = Path("data/uploads")
UPLOADS.mkdir(parents=True, exist_ok=True)

init_db()

@app.route("/", methods=["GET","POST"])
def index():
    results = []
    if request.method == "POST":
        if "file" in request.files:
            f = request.files["file"]
            path = UPLOADS / f.filename
            f.save(path)
            ingest_file(path)
            return redirect("/")

        if "url" in request.form and request.form["url"]:
            scrape_url(request.form["url"])

        if "query" in request.form:
            results = search(
                request.form["query"],
                filename_only=("filename_only" in request.form)
            )

    return render_template("index.html", results=results)

app.run(debug=True)
