from ai.resume_generator import generate_resume

resume = generate_resume(
    name="Divya Bala",
    skills="Python, SQL, Power BI, Machine Learning",
    projects="Sales Dashboard, Student Management System",
    goal="Data Analyst"
)

print(resume)