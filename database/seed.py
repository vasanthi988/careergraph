import os

from dotenv import load_dotenv
from neo4j import GraphDatabase


load_dotenv()

URI = os.getenv("COGNODB_URI")
USERNAME = os.getenv("COGNODB_USERNAME")
PASSWORD = os.getenv("COGNODB_PASSWORD")


driver = GraphDatabase.driver(
    URI,
    auth=(USERNAME, PASSWORD)
)


def seed_database(tx):
    query = """
    // Candidates
    MERGE (c1:Candidate {name: "Vasanthi Reddy"})
    MERGE (c2:Candidate {name: "Ananya Sharma"})

    // Skills
    MERGE (s1:Skill {name: "Python"})
    MERGE (s2:Skill {name: "SQL"})
    MERGE (s3:Skill {name: "Java"})
    MERGE (s4:Skill {name: "React"})
    MERGE (s5:Skill {name: "Machine Learning"})
    MERGE (s6:Skill {name: "Salesforce"})

    // Companies
    MERGE (co1:Company {name: "WEXA Technologies"})
    MERGE (co2:Company {name: "TechNova Solutions"})
    MERGE (co3:Company {name: "CloudWorks"})

    // Jobs
    MERGE (j1:Job {title: "Python Developer"})
    MERGE (j2:Job {title: "Full Stack Developer"})
    MERGE (j3:Job {title: "Data Analyst"})
    MERGE (j4:Job {title: "Salesforce Developer"})

    // Candidate 1 skills
    MERGE (c1)-[:HAS_SKILL]->(s1)
    MERGE (c1)-[:HAS_SKILL]->(s2)
    MERGE (c1)-[:HAS_SKILL]->(s3)
    MERGE (c1)-[:HAS_SKILL]->(s6)

    // Candidate 2 skills
    MERGE (c2)-[:HAS_SKILL]->(s1)
    MERGE (c2)-[:HAS_SKILL]->(s4)
    MERGE (c2)-[:HAS_SKILL]->(s5)

    // Job required skills
    MERGE (j1)-[:REQUIRES_SKILL]->(s1)
    MERGE (j1)-[:REQUIRES_SKILL]->(s2)

    MERGE (j2)-[:REQUIRES_SKILL]->(s1)
    MERGE (j2)-[:REQUIRES_SKILL]->(s3)
    MERGE (j2)-[:REQUIRES_SKILL]->(s4)

    MERGE (j3)-[:REQUIRES_SKILL]->(s1)
    MERGE (j3)-[:REQUIRES_SKILL]->(s2)
    MERGE (j3)-[:REQUIRES_SKILL]->(s5)

    MERGE (j4)-[:REQUIRES_SKILL]->(s6)

    // Jobs offered by companies
    MERGE (j1)-[:OFFERED_BY]->(co1)
    MERGE (j2)-[:OFFERED_BY]->(co2)
    MERGE (j3)-[:OFFERED_BY]->(co3)
    MERGE (j4)-[:OFFERED_BY]->(co1)
    """

    tx.run(query)


def main():
    print("Connecting to CognoDB...")

    try:
        with driver.session() as session:
            session.execute_write(seed_database)

        print("SUCCESS: Database seeded successfully!")

    except Exception as e:
        print("ERROR while seeding database:")
        print(type(e).__name__)
        print(e)

    finally:
        driver.close()


if __name__ == "__main__":
    main()