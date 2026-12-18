-- Aggregate before joining to avoid multiplying learner and mentor rows.
WITH requests(person, skill) AS (
  VALUES (1,'Python'),(2,'Python'),(2,'Python'),(3,'SQL'),(4,'C++')
), offers(person, skill) AS (
  VALUES (5,'Python'),(6,'C++'),(7,'C++')
), demand AS (
  SELECT skill, COUNT(DISTINCT person) AS learners FROM requests GROUP BY skill
), supply AS (
  SELECT skill, COUNT(DISTINCT person) AS mentors FROM offers GROUP BY skill
)
SELECT skill, learners, COALESCE(mentors,0) AS mentors,
       MAX(learners - COALESCE(mentors,0),0) AS unmet
FROM demand LEFT JOIN supply USING (skill)
ORDER BY unmet DESC, learners DESC, skill;
