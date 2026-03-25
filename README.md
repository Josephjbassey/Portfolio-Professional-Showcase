# Django Portfolio Template

A dynamic, fully customizable portfolio built with Django. This template is designed to be easily managed via the Django Admin interface and is ready for production deployment on platforms like Render or Railway.

## Features

- **Dynamic Content**: Manage your profile, services, social links, and portfolio items directly from the Admin panel.
- **Built-in Contact Form**: Messages are saved to the database, and you can reply directly from the Admin dashboard.
- **Production Ready**: Configured with WhiteNoise for static files and standard 12-factor app settings (Environment Variables).
- **Containerized**: Includes a Dockerfile for easy deployment anywhere.

## Local Setup

1. **Clone the repository**:
   ```bash
   git clone <your-repo-url>
   cd Portfolio
   ```

2. **Create a virtual environment**:
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows use `venv\Scripts\activate`
   ```

3. **Install dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

4. **Environment Variables**:
   Create a `.env` file in the project root:
   ```env
   DEBUG=True
   SECRET_KEY=your-local-secret-key
   ALLOWED_HOSTS=*
   ```

5. **Run Migrations and Create Superuser**:
   ```bash
   python manage.py migrate
   python manage.py createsuperuser
   ```

6. **Run the server**:
   ```bash
   python manage.py runserver
   ```

### Using Docker Compose (Alternative Local Setup)

If you have Docker installed, you can spin up the application quickly without installing Python locally:

1. **Build and start the container**:
   ```bash
   docker compose up --build
   ```

2. **Run migrations (in a separate terminal)**:
   ```bash
   docker compose exec web python manage.py migrate
   docker compose exec web python manage.py createsuperuser
   ```

The application will be available at `http://localhost:8000`.

## Deployment

This project is configured for easy deployment on **Render** or **Railway**. Both platforms can connect to your GitHub repository and deploy automatically.

### Required Environment Variables
Before deploying, ensure you configure the following Environment Variables in your platform's dashboard:
- `SECRET_KEY`: A long, random string.
- `DEBUG`: `False` (Required for production).
- `ALLOWED_HOSTS`: Your deployment URL (e.g., `your-app.onrender.com` or `your-app.up.railway.app`).
- `DATABASE_URL`: (Provided automatically if you provision a PostgreSQL database on Render/Railway).
- `PYTHON_VERSION`: `3.13.5`

### Deploying to Render
1. Push your code to GitHub.
2. Go to Render.com and create a new **Web Service**.
3. Connect your GitHub repository.
4. Render will automatically detect the `Dockerfile` or `Procfile`.
   - If it asks for the build command: `pip install -r requirements.txt && python manage.py migrate`
   - Start command (if not using Docker): `gunicorn portfolio_project.wsgi --log-file -`
5. Add the environment variables listed above.
6. Click **Create Web Service**.

### Deploying to Railway
1. Push your code to GitHub.
2. Go to Railway.app and create a **New Project**.
3. Select **Deploy from GitHub repo**.
4. Railway will automatically detect the `Dockerfile` and build it.
5. (Optional but Recommended) Add a PostgreSQL database to your Railway project.
6. Go to the variables tab and add the required environment variables.
7. Railway will automatically provide a `DATABASE_URL` if you added a database.

## Managing Content

Access the Admin Panel by navigating to `/admin` and logging in with your superuser credentials. From there, you can edit:
- **Portfolio Profile**: Your bio, profession, location, and main image.
- **Services**: Services you offer.
- **Media Items**: Your projects or gallery items.
- **Social Links**: Your networking links (icons attach automatically).
- **Contact Messages**: Read messages sent from the contact form and reply to them.
