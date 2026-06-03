from flask import Flask, render_template, request
import os
import pdfplumber

app = Flask(__name__)

UPLOAD_FOLDER = "uploads"
app.config["UPLOAD_FOLDER"] = UPLOAD_FOLDER


@app.route("/", methods=["GET", "POST"])
def home():
    if request.method == "POST":
        file = request.files["resume"]

        if file:
            filepath = os.path.join(app.config["UPLOAD_FOLDER"], file.filename)
            file.save(filepath)

            text = ""

            with pdfplumber.open(filepath) as pdf:
                for page in pdf.pages:
                    page_text = page.extract_text()
                    if page_text:
                        text += page_text + "\n"

            skills_list = [
                "Python",
                "SQL",
                "HTML",
                "CSS",
                "JavaScript",
                "NumPy",
                "Pandas",
                "Matplotlib",
                "Machine Learning",
                "NLP",
                "GitHub",
                "Streamlit"
            ]

            found_skills = []

            for skill in skills_list:
                if skill.lower() in text.lower():
                    found_skills.append(skill)

            score = int((len(found_skills) / len(skills_list)) * 100)

            missing_skills = []

            for skill in skills_list:
                if skill not in found_skills:
                    missing_skills.append(skill)

            job_role = "General IT Role"

            if "Machine Learning" in found_skills and "Python" in found_skills:
                job_role = "AI / ML Engineer"
            elif "SQL" in found_skills and "Pandas" in found_skills:
                job_role = "Data Analyst"

            return render_template(
                "result.html",
                score=score,
                job_role=job_role,
                found_skills=found_skills,
                missing_skills=missing_skills
            )

    return render_template("index.html")


if __name__ == "__main__":
    app.run(debug=True)