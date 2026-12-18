# Ayush Bhowmick

Information Science and Engineering student at Nitte Meenakshi Institute of Technology, Bengaluru. I’m interested in how the quality of data affects the software people use. My current focus is Python, SQL and data engineering.

[LinkedIn](https://www.linkedin.com/in/ayush-bhowmick27/) · [GitHub](https://github.com/Ayush851)

## Selected projects

Explore the AI-assisted portfolio rebuilds with setup instructions and tests. [MediCall](MediCall/) simulates appointments and orders. [Skill Exchange](SkillExchange/) supports peer matching and private conversations.

**MediCall · Python, Flask**  
A voice-based healthcare assistant for booking appointments and ordering medicines. I integrated speech recognition to make these tasks more accessible to visually impaired users.

**Peer-to-Peer Skill Exchange · JavaScript, MySQL, HTML, CSS**  
I built a platform for people to find collaborators and exchange skills. Features include sign-in, skill matching and basic communication.

## Analytics work samples

These AI-assisted exercises use synthetic data inspired by the projects above. Run both with Python 3 from the repository root. No packages or private records are required.

| Question | Code | Finding |
| --- | --- | --- |
| Which voice commands need more testing? | [Python analysis](python/analyze.py) | Booking succeeded in 3 of 4 trials and ordering in 2 of 4. |
| Which skills have unmet demand? | [SQL analysis](sql/demand.sql) | Python has two learners and one mentor. SQL has one learner and no mentor. |

Run `python3 python/analyze.py` and `python3 sql/run.py`.

The voice sample is too small to estimate real accuracy. A larger evaluation should include varied speakers and background noise. The SQL example assumes one learner per mentor per skill and counts each person once per skill.
