import os

from dotenv import load_dotenv
from neo4j import GraphDatabase


load_dotenv()

uri = os.getenv("COGNODB_URI")
username = os.getenv("COGNODB_USERNAME")
password = os.getenv("COGNODB_PASSWORD")

print("Connecting to CognoDB...")

driver = GraphDatabase.driver(
    uri,
    auth=(username, password)
)

try:
    driver.verify_connectivity()
    print("SUCCESS: Connected to CognoDB!")

    with driver.session() as session:
        result = session.run("RETURN 1 AS test")

        record = result.single()

        print("Test query result:", record["test"])

except Exception as e:
    print("CONNECTION ERROR:")
    print(type(e).__name__)
    print(e)

finally:
    driver.close()