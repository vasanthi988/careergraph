# CareerGraph

CareerGraph is a graph database application that connects candidates, their skills, job opportunities, and companies using CognoDB.

The application helps identify suitable jobs for a candidate by comparing the skills a candidate has with the skills required by available jobs.

---

## 1. Project Overview

CareerGraph demonstrates how a graph database can be used for career and job matching.

The application stores:

- Candidates
- Skills
- Jobs
- Companies

These entities are connected through relationships such as:

- `HAS_SKILL`
- `REQUIRES_SKILL`
- `OFFERED_BY`

The application uses Flask for the web interface and the official Neo4j Python driver to communicate with CognoDB.

---

## 2. Why a Graph Database?

Job matching is naturally relationship-oriented.

A candidate is connected to multiple skills, while each job is connected to the skills it requires. Jobs are also connected to companies.

A graph database makes it straightforward to traverse these relationships.

For example:

```text
Candidate
    |
    | HAS_SKILL
    v
  Skill
    ^
    | REQUIRES_SKILL
    |
   Job
    |
    | OFFERED_BY
    v
 Company