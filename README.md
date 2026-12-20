# Fitness Tracker
This is a small project that allows user to login and track their workouts, and also includes a calendar that shows the date that you exercised. 

## Requirements
- Python 3.14.7
- Django 6.0.7
- Packages listed in `requirements.txt`
## Installation

1. Clone the repository:
   ```bash
   git clone https://github.com/your-username/fitness_project.git
   cd fitness_project
   ```

2. Create and activate a virtual environment:
   ```bash
   python -m venv venv

   # macOS/Linux
   source venv/bin/activate

   # Windows
   venv\Scripts\activate
   ```

3. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

4. Apply database migrations:
   ```bash
   python manage.py migrate
   ```

5. (Optional) Create an admin account:
   ```bash
   python manage.py createsuperuser
   ```

6. Start the development server:
   ```bash
   python manage.py runserver
   ```
Then open http://127.0.0.1:8000/ in your browser.

## Usage
- Sign up at `/signup/`, then log in.
- Add workouts at `/add/`.
- View your calendar and statistics at `/statistics/`.

## Future Improvements
Planned features and improvements:
- [ ] Track personal records per exercise
- [ ] Using Django Rest framework to transform the web app into mobile app
