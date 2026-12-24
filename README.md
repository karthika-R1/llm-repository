Resume Screening System
1. Purpose

This project analyzes resumes and gives a score based on job requirements. It also provides reasons for the score.

2. Architecture
User uploads a resume.
System extracts resume details.
Resume is compared with job requirements.
System generates a score and reasons.
Results are displayed to the user.
3. Setup

Clone the project:

bash
git clone <repository-url>
cd <project-folder>


Install dependencies:

bash
pip install -r requirements.txt

4. .env.example

Create a .env.example file:

env
APP_ENV=development
API_KEY=your_api_key
HOST=127.0.0.1
PORT=8000


Copy it to .env and add the required values.

5. Run the Project
bash
python main.py


Open: http://127.0.0.1:8000

6. Example cURL
bash
curl -X POST http://127.0.0.1:8000/analyze \
-H "Content-Type: application/json" \
-d '{"job_description":"Python developer"}'


Note: Adjust the API endpoint and input fields according to your project.

7. Limitations
Resume details may not be extracted correctly.
Scores may not always be accurate.
Different resume formats may affect results.
8. Fairness Note

The system may produce biased results. It should not reject candidates automatically. Human review is important to ensure fair hiring decisions.

9. Pull Request
Create a new branch.
Commit your changes.
Open a Pull Request on GitHub.
Review the changes.
Merge after approval.
10. Demo (5 Minutes)
Minute 1: Introduce the project.
Minute 2: Upload a resume.
Minute 3: Show structured resume output.
Minute 4: Show the score and reasons.
Minute 5: Show one failure case and explain it.
11. Common Questions

Q: Can it be wrong?

Yes. It may miss information or give an incorrect score. Human review is necessary.

Q: How do you stop bias?

We test with different resumes, avoid unnecessary personal information, and use human review before making hiring decisions.