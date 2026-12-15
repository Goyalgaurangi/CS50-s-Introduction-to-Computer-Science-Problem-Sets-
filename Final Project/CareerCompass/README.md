# CareerCompass

#### Video Demo:  (https://drive.google.com/file/d/1tXyJNbeWAv1qurwMQq3LCQJih2oO0Wx2/view?usp=sharing)

#### Description:

CareerCompass is a career exploration and learning-planning web application. It is designed for students and other people who are unsure which career direction to explore. Choosing a career can feel confusing because there are many options, and it is not always clear what a particular job involves, which skills are useful, or what steps a beginner can take. CareerCompass brings basic career information and planning features together in one place so that users can explore options at their own pace.

The main goal of the project is to make career exploration easier to understand and more organised. A user can browse careers, search for a role, read information about it, answer a short interest-based quiz, and use a learning roadmap to see possible next steps. Registered users can save careers they want to revisit and track completed roadmap steps through a personal dashboard. The application is intended as a starting point for exploration, not as a professional career-counselling service or a tool that decides someone's future.

## Main Features

**Career exploration and search:** The careers page displays sample roles from different areas, including technology, design, business, finance, education, and engineering. Users can browse the available options and search or filter the list to find roles that interest them.

**Career details:** Each career has a detail page with a short summary, examples of typical daily work, useful skills, and education notes. This helps users understand what a role may involve before deciding whether to research it further.

**Interest-based career quiz:** The quiz asks a small set of questions about activities and tasks a user may enjoy. The application uses the selected answers to show related career suggestions. The quiz is deliberately presented as a discovery aid rather than a formal aptitude or personality assessment. Its suggestions should be treated as ideas to investigate, not as a fixed judgement about a user's abilities.

**Learning roadmaps:** Sample roadmaps break a career learning journey into smaller steps. For example, a roadmap may begin with basic concepts, move on to relevant tools or skills, and finish with a beginner project. This structure is intended to make a large goal feel more manageable.

**Accounts, saved careers, and progress tracking:** Users can register and log in. They can save careers for later and mark roadmap steps as complete. The dashboard brings saved careers and completed-step progress together so users can keep track of their exploration.

## Files and Project Structure

- `app.py` contains the Python Flask application. It defines the website routes, handles form submissions, manages registration and login, reads and writes application data, creates the SQLite tables, and inserts the initial sample career and roadmap records. It also contains the quiz questions and the logic used to turn answers into career suggestions.
- `requirements.txt` lists the Python packages needed to run the application. Installing these packages provides Flask and the supporting libraries used by the project.
- `templates/base.html` is the shared page layout. It provides the common structure used by the other HTML pages.
- `templates/index.html` contains the homepage and its introduction to CareerCompass.
- `templates/careers.html` displays the career list and the controls used to explore available roles.
- `templates/career_detail.html` displays information about an individual career and its learning roadmap.
- `templates/auth.html` contains the account registration and login interface.
- `templates/quiz.html` displays the career discovery questions.
- `templates/quiz_results.html` displays the career suggestions generated from the quiz answers.
- `templates/dashboard.html` displays a signed-in user's saved careers and learning progress.
- `static/style.css` contains the visual design of the application, including layout, colours, spacing, and responsive styling.
- `static/app.js` contains the small amount of client-side JavaScript used for browser interactions.
- `careercompass.db` is created automatically when the application is first run. It stores user accounts, career records, roadmap steps, saved careers, and progress information. It is generated data and does not need to be created manually.

## Technology Choices and Design Decisions

I used **Python with Flask** for the backend because Flask makes it possible to build a small web application with clear routes and form handling without requiring a large framework. **HTML** is used to structure the pages, **CSS** is used to style them, and **JavaScript** supports simple interactions in the browser. This separation keeps the project understandable and makes it easier to improve one part without rewriting the whole application.

I chose **SQLite** for data storage because it is lightweight and works well for a small educational project. It does not require a separate database server, so the application can create and use its database file automatically. The database uses related tables for users, careers, roadmap steps, saved careers, and progress. This avoids storing all information in one large text field and allows the application to connect a user's saved items and progress to the relevant records.

I included account-based saving and progress tracking because career exploration often happens over time. A user may want to compare several careers or return to a roadmap later rather than make every decision in one visit. I also chose a short quiz because it offers an approachable way to begin exploring, while keeping its limitations clear: a few preference questions cannot fully measure someone's interests, strengths, or suitability for a profession.

## Running the Project

The project can be run in GitHub Codespaces or in a local Python environment. In the project terminal, create and activate a virtual environment, install the dependencies, and start the Flask application:

```bash
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
python3 app.py
```

When the server starts in GitHub Codespaces, open the forwarded port **5000** in the browser. The application creates `careercompass.db` and its initial sample data automatically on the first run. Keep the terminal session running while using the website.

## Limitations and Future Improvements

The career descriptions and roadmaps currently included are sample content. Salary figures shown for some roles are illustrative placeholders, not verified or guaranteed salary data. The global salary field is broad because salaries vary by country, experience, employer, and many other factors. Before using this information to make an important decision, users should check current requirements and salary information from reliable sources in the country where they plan to work.

The quiz is a basic interest-discovery feature and is not a scientifically validated assessment. Its results are suggestions only. The project is also an educational prototype rather than a production-ready service. Before public deployment, the development secret key must be replaced with a secure environment-based value, debug mode must be disabled, and additional protections such as CSRF protection, secure session settings, HTTPS, and appropriate privacy practices should be added.

Possible future improvements include adding more careers and country-specific information, linking to trustworthy education and learning resources, updating salary information with cited sources, expanding the quiz, and adding more detailed progress visualisations. These improvements would make CareerCompass more useful while keeping its central purpose the same: helping people explore options and plan practical next steps.
