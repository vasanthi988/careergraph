from flask import Flask, render_template, request

from services.graph_service import GraphService


app = Flask(__name__)


@app.route("/")
def home():
    service = GraphService()

    try:
        candidates = service.get_candidates()
        jobs = service.get_jobs()

        return render_template(
            "index.html",
            candidates=candidates,
            jobs=jobs,
            matches=None,
            selected_candidate=None
        )

    finally:
        service.close()


@app.route("/match", methods=["POST"])
def match_jobs():
    candidate_name = request.form.get("candidate_name")

    service = GraphService()

    try:
        candidates = service.get_candidates()
        jobs = service.get_jobs()
        skills = service.get_candidate_skills(candidate_name)
        matches = service.get_job_matches(candidate_name)

        return render_template(
            "index.html",
            candidates=candidates,
            jobs=jobs,
            skills=skills,
            matches=matches,
            selected_candidate=candidate_name
        )

    finally:
        service.close()


if __name__ == "__main__":
    app.run(
        debug=True,
        host="127.0.0.1",
        port=5000
    )