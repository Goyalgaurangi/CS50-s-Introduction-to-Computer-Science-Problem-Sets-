from flask import Flask, render_template, request, redirect, url_for, session, flash
from werkzeug.security import generate_password_hash, check_password_hash
import sqlite3
from pathlib import Path

app = Flask(__name__)
app.secret_key = "change-this-secret-key-before-deployment"
DB = Path(__file__).with_name("careercompass.db")

def connect():
    con = sqlite3.connect(DB)
    con.row_factory = sqlite3.Row
    con.execute("PRAGMA foreign_keys = ON")
    return con

def init_db():
    with connect() as con:
        con.executescript("""
        CREATE TABLE IF NOT EXISTS users (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            email TEXT UNIQUE NOT NULL,
            password_hash TEXT NOT NULL
        );
        CREATE TABLE IF NOT EXISTS careers (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            title TEXT NOT NULL,
            category TEXT NOT NULL,
            summary TEXT NOT NULL,
            daily_work TEXT NOT NULL,
            skills TEXT NOT NULL,
            education TEXT NOT NULL,
            india_salary TEXT NOT NULL,
            global_salary TEXT NOT NULL,
            tags TEXT NOT NULL
        );
        CREATE TABLE IF NOT EXISTS roadmap_steps (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            career_id INTEGER NOT NULL REFERENCES careers(id) ON DELETE CASCADE,
            step_number INTEGER NOT NULL,
            title TEXT NOT NULL,
            description TEXT NOT NULL
        );
        CREATE TABLE IF NOT EXISTS saved_careers (
            user_id INTEGER NOT NULL REFERENCES users(id) ON DELETE CASCADE,
            career_id INTEGER NOT NULL REFERENCES careers(id) ON DELETE CASCADE,
            PRIMARY KEY (user_id, career_id)
        );
        CREATE TABLE IF NOT EXISTS user_progress (
            user_id INTEGER NOT NULL REFERENCES users(id) ON DELETE CASCADE,
            step_id INTEGER NOT NULL REFERENCES roadmap_steps(id) ON DELETE CASCADE,
            completed INTEGER NOT NULL DEFAULT 0,
            PRIMARY KEY (user_id, step_id)
        );
        """)
        if con.execute("SELECT COUNT(*) FROM careers").fetchone()[0] == 0:
            seed_data(con)

def seed_data(con):
    careers = [
        ("Cybersecurity Analyst","Technology","Helps protect computers, networks and information from digital threats.","Reviews security alerts, checks systems and helps investigate suspicious activity.","Networking, Linux, security basics, problem-solving","A computer-related degree can help, but practical skills and projects also matter.","₹3–8 lakh/year (illustrative entry-level range)","Varies widely by country and experience","technology,security,investigation,computers"),
        ("Data Analyst","Technology","Uses data to answer questions and help organisations make decisions.","Cleans spreadsheets, writes queries, builds charts and explains findings.","Excel, SQL, statistics, Python, communication","A degree in many fields can be relevant; build data projects and learn core tools.","₹3–7 lakh/year (illustrative entry-level range)","Varies widely by country and experience","technology,data,analysis,math"),
        ("Software Developer","Technology","Designs, builds and maintains software and applications.","Writes code, tests features, fixes bugs and works with a team.","Programming, problem-solving, Git, databases","Computer science is a common route, but portfolios and practical ability matter too.","₹3–8 lakh/year (illustrative entry-level range)","Varies widely by country and experience","technology,coding,building,computers"),
        ("UI/UX Designer","Design","Makes digital products easier and more pleasant to use.","Researches user needs, sketches layouts and tests designs.","User research, wireframing, visual design, communication","A design degree can help; a strong portfolio is especially important.","₹3–7 lakh/year (illustrative entry-level range)","Varies widely by country and experience","design,creativity,people,technology"),
        ("Digital Marketing Specialist","Business","Helps organisations reach audiences through online channels.","Plans campaigns, studies results and improves online content.","Writing, analytics, SEO, social media, creativity","Many education backgrounds are accepted; practical campaign work helps.","₹2.5–6 lakh/year (illustrative entry-level range)","Varies widely by country and experience","business,communication,creativity,marketing"),
        ("Financial Analyst","Finance","Studies financial information to support business decisions.","Reviews reports, builds spreadsheets and prepares forecasts.","Excel, accounting, analysis, communication","Finance, commerce, economics or related study is useful.","₹3–7 lakh/year (illustrative entry-level range)","Varies widely by country and experience","finance,analysis,math,business"),
        ("Teacher / Educator","Education","Helps learners understand subjects and develop skills.","Plans lessons, explains topics and gives feedback.","Subject knowledge, communication, patience, planning","Requirements depend on the country, level and education system.","Varies by role and institution","Varies by country and institution","education,people,communication"),
        ("Mechanical Engineer","Engineering","Designs, analyses and improves machines and mechanical systems.","Creates designs, tests components and solves engineering problems.","Math, physics, CAD, problem-solving, teamwork","A relevant engineering qualification is generally required for engineering roles.","₹3–6 lakh/year (illustrative entry-level range)","Varies widely by country and experience","engineering,design,math,building")
    ]
    con.executemany("""INSERT INTO careers
    (title,category,summary,daily_work,skills,education,india_salary,global_salary,tags)
    VALUES (?,?,?,?,?,?,?,?,?)""", careers)
    roadmaps = {
        "Cybersecurity Analyst":[("Learn computer basics","Understand operating systems, files, hardware and how the internet works."),("Learn networking","Study IP addresses, DNS, ports and common network concepts."),("Explore Linux","Practise basic commands and understand permissions and files."),("Study security foundations","Learn common threats, defensive practices and safe lab principles."),("Build a beginner project","Document a small defensive security or log-analysis project.")],
        "Data Analyst":[("Learn spreadsheets","Practise sorting, formulas, charts and cleaning small datasets."),("Learn SQL","Practise SELECT, WHERE, GROUP BY and JOIN."),("Study basic statistics","Understand averages, percentages, distributions and comparisons."),("Learn a visualisation tool","Create clear charts and a simple dashboard."),("Build a portfolio project","Analyse a public dataset and explain your findings.")],
        "Software Developer":[("Choose one beginner language","Learn variables, conditions, loops and functions."),("Practise problem solving","Solve small programming exercises regularly."),("Learn Git basics","Save code and track changes in a repository."),("Build a small application","Create a useful app with a simple interface."),("Learn databases and testing","Store data safely and test important features.")],
        "UI/UX Designer":[("Observe everyday apps","Notice what feels clear or confusing and why."),("Learn design basics","Study layout, spacing, colour, typography and accessibility."),("Practise wireframes","Sketch simple screens before adding visual detail."),("Learn a design tool","Create clickable prototypes and test them."),("Build a case study","Explain the problem, design choices and feedback.")],
        "Digital Marketing Specialist":[("Understand audiences","Learn how people discover and choose products or services."),("Learn content basics","Practise clear writing and simple content planning."),("Explore SEO","Understand search intent, keywords and useful page content."),("Learn analytics","Read basic campaign and website performance measures."),("Create a sample campaign","Plan a small campaign and define how success is measured.")],
        "Financial Analyst":[("Strengthen spreadsheet skills","Practise formulas, tables and charts."),("Learn accounting basics","Understand revenue, costs, assets and financial statements."),("Study business maths","Practise percentages, ratios and interpreting trends."),("Learn financial modelling","Build a simple, clearly labelled practice model."),("Create an analysis report","Use public sample data and explain assumptions.")],
        "Teacher / Educator":[("Choose a subject area","Identify the topics you can explain and want to teach."),("Study how people learn","Explore lesson planning and different learning needs."),("Practise explaining","Create short explanations and check understanding."),("Learn assessment basics","Write clear practice questions and useful feedback."),("Check local requirements","Research the qualifications required in your country and teaching level.")],
        "Mechanical Engineer":[("Strengthen maths and physics","Review core concepts used in mechanics."),("Learn engineering drawing","Practise reading dimensions and technical diagrams."),("Explore CAD","Create simple 2D drawings or 3D models."),("Study materials and mechanics","Understand forces, motion and material properties."),("Build a documented project","Design a simple mechanism and explain your decisions.")]
    }
    for title, steps in roadmaps.items():
        cid = con.execute("SELECT id FROM careers WHERE title=?", (title,)).fetchone()["id"]
        con.executemany("INSERT INTO roadmap_steps (career_id,step_number,title,description) VALUES (?,?,?,?)",
                        [(cid, i+1, t, d) for i,(t,d) in enumerate(steps)])

@app.context_processor
def common_data():
    return {"current_user": session.get("user_name")}

@app.route("/")
def home():
    with connect() as con:
        categories = [r["category"] for r in con.execute("SELECT DISTINCT category FROM careers ORDER BY category")]
        featured = con.execute("SELECT * FROM careers ORDER BY title LIMIT 4").fetchall()
    return render_template("index.html", categories=categories, featured=featured)

@app.route("/careers")
def careers():
    q = request.args.get("q","").strip()
    category = request.args.get("category","").strip()
    sql = "SELECT * FROM careers WHERE (title LIKE ? OR summary LIKE ? OR skills LIKE ? OR tags LIKE ?)"
    like = f"%{q}%"
    params = [like,like,like,like]
    if category:
        sql += " AND category=?"
        params.append(category)
    sql += " ORDER BY title"
    with connect() as con:
        rows = con.execute(sql, params).fetchall()
        cats = [r["category"] for r in con.execute("SELECT DISTINCT category FROM careers ORDER BY category")]
    return render_template("careers.html", careers=rows, categories=cats, q=q, selected=category)

@app.route("/career/<int:career_id>")
def career_detail(career_id):
    with connect() as con:
        career = con.execute("SELECT * FROM careers WHERE id=?", (career_id,)).fetchone()
        if not career:
            return "Career not found", 404
        steps = con.execute("SELECT * FROM roadmap_steps WHERE career_id=? ORDER BY step_number", (career_id,)).fetchall()
        saved = False
        done_ids = set()
        if session.get("user_id"):
            saved = con.execute("SELECT 1 FROM saved_careers WHERE user_id=? AND career_id=?",
                                (session["user_id"],career_id)).fetchone() is not None
            done_ids = {r["step_id"] for r in con.execute("""SELECT up.step_id FROM user_progress up
                         JOIN roadmap_steps rs ON rs.id=up.step_id
                         WHERE up.user_id=? AND rs.career_id=? AND up.completed=1""",
                         (session["user_id"],career_id))}
    return render_template("career_detail.html", career=career, steps=steps, saved=saved, done_ids=done_ids)

@app.route("/register", methods=["GET","POST"])
def register():
    if request.method == "POST":
        name,email,password = (request.form.get(x,"").strip() for x in ("name","email","password"))
        if not name or not email or len(password) < 8:
            flash("Enter your name and email, and use a password with at least 8 characters.")
            return redirect(url_for("register"))
        try:
            with connect() as con:
                con.execute("INSERT INTO users (name,email,password_hash) VALUES (?,?,?)",
                            (name,email,generate_password_hash(password)))
            flash("Account created. You can now log in.")
            return redirect(url_for("login"))
        except sqlite3.IntegrityError:
            flash("That email is already registered.")
    return render_template("auth.html", mode="register")

@app.route("/login", methods=["GET","POST"])
def login():
    if request.method == "POST":
        email,password = request.form.get("email","").strip(),request.form.get("password","")
        with connect() as con:
            user = con.execute("SELECT * FROM users WHERE email=?", (email,)).fetchone()
        if user and check_password_hash(user["password_hash"],password):
            session["user_id"],session["user_name"] = user["id"],user["name"]
            return redirect(url_for("dashboard"))
        flash("Email or password was not recognised.")
    return render_template("auth.html", mode="login")

@app.route("/logout")
def logout():
    session.clear()
    return redirect(url_for("home"))

@app.route("/save/<int:career_id>", methods=["POST"])
def save_career(career_id):
    if not session.get("user_id"):
        flash("Log in to save careers.")
        return redirect(url_for("login"))
    with connect() as con:
        exists = con.execute("SELECT 1 FROM saved_careers WHERE user_id=? AND career_id=?",
                             (session["user_id"],career_id)).fetchone()
        if exists:
            con.execute("DELETE FROM saved_careers WHERE user_id=? AND career_id=?",
                        (session["user_id"],career_id))
        else:
            con.execute("INSERT OR IGNORE INTO saved_careers VALUES (?,?)",
                        (session["user_id"],career_id))
    return redirect(url_for("career_detail",career_id=career_id))

@app.route("/progress/<int:step_id>", methods=["POST"])
def toggle_progress(step_id):
    if not session.get("user_id"):
        flash("Log in to track your learning progress.")
        return redirect(url_for("login"))
    with connect() as con:
        row = con.execute("SELECT completed FROM user_progress WHERE user_id=? AND step_id=?",
                          (session["user_id"],step_id)).fetchone()
        if row and row["completed"]:
            con.execute("UPDATE user_progress SET completed=0 WHERE user_id=? AND step_id=?",
                        (session["user_id"],step_id))
        else:
            con.execute("INSERT INTO user_progress (user_id,step_id,completed) VALUES (?,?,1) "
                        "ON CONFLICT(user_id,step_id) DO UPDATE SET completed=1",
                        (session["user_id"],step_id))
        career = con.execute("SELECT career_id FROM roadmap_steps WHERE id=?", (step_id,)).fetchone()
    return redirect(url_for("career_detail",career_id=career["career_id"]))

@app.route("/dashboard")
def dashboard():
    if not session.get("user_id"):
        return redirect(url_for("login"))
    uid = session["user_id"]
    with connect() as con:
        saved = con.execute("""SELECT c.* FROM careers c JOIN saved_careers s ON s.career_id=c.id
                               WHERE s.user_id=? ORDER BY c.title""",(uid,)).fetchall()
        total = con.execute("""SELECT COUNT(*) FROM user_progress WHERE user_id=? AND completed=1""",(uid,)).fetchone()[0]
    return render_template("dashboard.html", saved=saved, completed=total)

@app.route("/quiz", methods=["GET","POST"])
def quiz():
    questions = [
        ("Which activity sounds most interesting?", [("Solving computer or technical problems","technology"),("Understanding numbers and patterns","analysis"),("Creating visuals or experiences","design"),("Helping or teaching people","people")]),
        ("What kind of task would you enjoy?", [("Investigating why something went wrong","security"),("Finding meaning in information","data"),("Making something new","creative"),("Planning and organising work","business")]),
        ("Which school or work topic attracts you most?", [("Computers and science","technology"),("Maths and logical problems","analysis"),("Art, writing or media","creative"),("Society, people or communication","people")]),
        ("What would you like your work to involve?", [("Building or improving systems","technology"),("Researching and explaining findings","analysis"),("Designing and communicating ideas","creative"),("Supporting people or teams","people")])
    ]
    if request.method == "POST":
        scores = {"technology":0,"analysis":0,"design":0,"people":0,"security":0,"data":0,"creative":0,"business":0}
        for i in range(len(questions)):
            answer = request.form.get(f"q{i}")
            if answer in scores:
                scores[answer] += 1
        # Map quiz themes to career categories and related roles; this is a starting point, not a definitive assessment.
        mapping = {
            "technology": ["Software Developer","Cybersecurity Analyst"],
            "security": ["Cybersecurity Analyst"],
            "analysis": ["Data Analyst","Financial Analyst"],
            "data": ["Data Analyst"],
            "design": ["UI/UX Designer"],
            "creative": ["UI/UX Designer","Digital Marketing Specialist"],
            "people": ["Teacher / Educator","Digital Marketing Specialist"],
            "business": ["Digital Marketing Specialist","Financial Analyst"]
        }
        ranked = sorted(scores.items(), key=lambda x:x[1], reverse=True)
        chosen = []
        for key,score in ranked:
            if score:
                for title in mapping.get(key,[]):
                    if title not in chosen:
                        chosen.append(title)
        with connect() as con:
            results = []
            for title in chosen[:4]:
                row = con.execute("SELECT * FROM careers WHERE title=?", (title,)).fetchone()
                if row: results.append(row)
        return render_template("quiz_results.html", results=results)
    return render_template("quiz.html", questions=questions)

if __name__ == "__main__":
    init_db()
    app.run(debug=True)
