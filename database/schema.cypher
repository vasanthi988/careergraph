// Create indexes for faster lookups

CREATE INDEX candidate_name_index IF NOT EXISTS
FOR (c:Candidate)
ON (c.name);

CREATE INDEX skill_name_index IF NOT EXISTS
FOR (s:Skill)
ON (s.name);

CREATE INDEX job_title_index IF NOT EXISTS
FOR (j:Job)
ON (j.title);

CREATE INDEX company_name_index IF NOT EXISTS
FOR (co:Company)
ON (co.name);