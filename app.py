
"""
Password Safety Hub - Flask Server

Privacy:
- Serves HTML templates and static assets.
- Does not receive, process, log, or store passwords.
- Password analysis runs entirely in the user's browser.
"""

from flask import Flask, render_template, Response

app = Flask(__name__)


# Allow search engines to crawl the website
@app.route("/robots.txt")
def robots():
    content = """User-agent: *
Allow: /
"""
    return Response(content, mimetype="text/plain")



# Sitemap for search engines
@app.route("/sitemap.xml")
def sitemap():
    content = """<?xml version="1.0" encoding="UTF-8"?>
<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">
  <url><loc>https://password-safety-hub.onrender.com/</loc></url>
  <url><loc>https://password-safety-hub.onrender.com/learn</loc></url>
</urlset>
"""
    return Response(content, mimetype="application/xml")


# Home page
@app.route("/")
def home():
    return render_template("index.html")


# Learn page
@app.route("/learn")
def learn():
    return render_template("learn.html")


if __name__ == "__main__":
    print("-------------------------------------------------------")
    print(" Password Safety Hub is starting locally...")
    print(" Open your browser at: http://127.0.0.1:5000")
    print(" Privacy Notice: All password analysis is browser-side.")
    print("-------------------------------------------------------")

    app.run(debug=True, host="127.0.0.1", port=5000)
