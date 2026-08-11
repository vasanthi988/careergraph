from services.graph_service import GraphService


service = GraphService()

try:
    print("\n==============================")
    print("TEST 1: GET CANDIDATES")
    print("==============================")

    candidates = service.get_candidates()
    print(candidates)


    print("\n==============================")
    print("TEST 2: GET VASANTHI'S SKILLS")
    print("==============================")

    skills = service.get_candidate_skills("Vasanthi Reddy")
    print(skills)


    print("\n==============================")
    print("TEST 3: GET JOBS")
    print("==============================")

    jobs = service.get_jobs()

    for job in jobs:
        print(
            f"{job['title']} - {job['company']}"
        )


    print("\n==============================")
    print("TEST 4: GET JOB MATCHES")
    print("==============================")

    matches = service.get_job_matches("Vasanthi Reddy")

    for match in matches:
        print(
            f"Job: {match['job']}"
        )

        print(
            f"Company: {match['company']}"
        )

        print(
            f"Matched Skills: "
            f"{match['matched_skills']}/"
            f"{match['total_required_skills']}"
        )

        print(
            f"Match Percentage: "
            f"{match['match_percentage']}%"
        )

        print("------------------------------")


finally:
    service.close()