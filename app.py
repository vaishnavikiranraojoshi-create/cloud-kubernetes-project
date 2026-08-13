from flask import Flask, jsonify

app = Flask(__name__)


@app.route("/")
def home():
    return """
    <html>
        <head>
            <title>Cloud Kubernetes Project</title>
        </head>

        <body>
            <h1>☁️ Cloud Kubernetes Application - Version 2</h1>

            <h2>Application Status: Running ✅</h2>

            <hr>

            <p><b>Application:</b> Flask</p>
            <p><b>Containerization:</b> Docker</p>
            <p><b>Orchestration:</b> Kubernetes</p>
            <p><b>Cloud Platform:</b> Google Cloud (GKE) — Target Deployment</p>

            <hr>

            <p>
                This application is part of my
                Cloud Computing Internship Project.
            </p>
        </body>
    </html>
    """


@app.route("/health")
def health():
    return jsonify({
        "status": "healthy"
    })


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)