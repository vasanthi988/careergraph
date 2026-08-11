import os

from dotenv import load_dotenv
from neo4j import GraphDatabase


load_dotenv()


class GraphService:
    def __init__(self):
        self.uri = os.getenv("COGNODB_URI")
        self.username = os.getenv("COGNODB_USERNAME")
        self.password = os.getenv("COGNODB_PASSWORD")

        self.driver = GraphDatabase.driver(
            self.uri,
            auth=(self.username, self.password)
        )

    def close(self):
        self.driver.close()

    def get_candidates(self):
        query = """
        MATCH (c:Candidate)
        RETURN c.name AS name
        ORDER BY c.name
        """

        with self.driver.session() as session:
            result = session.run(query)
            return [record["name"] for record in result]

    def get_candidate_skills(self, candidate_name):
        query = """
        MATCH (c:Candidate {name: $candidate_name})
              -[:HAS_SKILL]->(s:Skill)
        RETURN s.name AS skill
        ORDER BY s.name
        """

        with self.driver.session() as session:
            result = session.run(
                query,
                candidate_name=candidate_name
            )
            return [record["skill"] for record in result]

    def get_jobs(self):
        query = """
        MATCH (j:Job)-[:OFFERED_BY]->(company:Company)
        RETURN
            j.title AS title,
            company.name AS company
        ORDER BY j.title
        """

        with self.driver.session() as session:
            result = session.run(query)

            return [
                {
                    "title": record["title"],
                    "company": record["company"]
                }
                for record in result
            ]

    def get_job_matches(self, candidate_name):
        query = """
        MATCH (c:Candidate {name: $candidate_name})
              -[:HAS_SKILL]->(skill:Skill)

        MATCH (job:Job)
              -[:REQUIRES_SKILL]->(skill)

        WITH c, job, COUNT(DISTINCT skill) AS matched_skills

        MATCH (job)-[:REQUIRES_SKILL]->(required_skill:Skill)

        WITH
            job,
            matched_skills,
            COUNT(DISTINCT required_skill) AS total_required_skills

        MATCH (job)-[:OFFERED_BY]->(company:Company)
        RETURN
    job.title AS job,
    company.name AS company,
    matched_skills,
    total_required_skills,
    100.0 * matched_skills / total_required_skills AS match_percentage

ORDER BY match_percentage DESC

    
        """

        with self.driver.session() as session:
            result = session.run(
                query,
                candidate_name=candidate_name
            )

            return [
                {
                    "job": record["job"],
                    "company": record["company"],
                    "matched_skills": record["matched_skills"],
                    "total_required_skills": record["total_required_skills"],
                    "match_percentage": record["match_percentage"]
                }
                for record in result
            ]