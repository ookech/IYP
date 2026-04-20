# IFY Alumni Platform

A fullstack platform built with Django to connect IFY bootcamp graduates across all cohorts. Alumni can create profiles, discover each other, share opportunities, and stay connected beyond the bootcamp.

## Features

- **User Profiles**: Create and edit detailed profiles with cohort, graduation year, bio, skills, location, LinkedIn/GitHub links, and profile pictures
- **Discovery**: Search and browse alumni profiles by name, cohort, skills, or location
- **Opportunities**: Share jobs, projects, events with contact info
- **Connections**: Send/accept connection requests to network
- **Community Feed**: Post updates, like posts, and engage with comments
- **Responsive Design**: Modern UI with Bootstrap, background images, and intuitive navigation
- **Authentication**: Secure login and registration system

## Tech Stack

- **Backend**: Django 6.0
- **Frontend**: Django Templates with Bootstrap 5, Font Awesome icons, custom CSS
- **Database**: SQLite (development), can be configured for PostgreSQL/MySQL in production
- **Media Handling**: Pillow for image uploads
- **Styling**: Custom CSS with background images from Unsplash

## Setup Instructions

1. **Clone or navigate to the project directory**:
   ```
   cd c:\Users\user\OneDrive\Documentos\IYF
   ```

2. **Install dependencies**:
   ```
   pip install -r requirements.txt
   ```

3. **Run migrations**:
   ```
   python manage.py makemigrations
   python manage.py migrate
   ```

4. **Collect static files**:
   ```
   python manage.py collectstatic
   ```

5. **Create a superuser**:
   ```
   python manage.py createsuperuser
   ```

6. **Run the development server**:
   ```
   python manage.py runserver
   ```

7. **Access the platform**:
   - Open http://127.0.0.1:8000 in your browser
   - Admin panel: http://127.0.0.1:8000/admin

## Usage

- **Register**: Create a new account
- **Login**: Access your account
- **Edit Profile**: Fill in your details to be discoverable
- **Browse Profiles**: Search for alumni by various criteria
- **Connect**: Send connection requests to network
- **Share Opportunities**: Post jobs, projects, or events
- **Post Updates**: Share thoughts, like posts, and comment
- **Community**: Engage in discussions and build relationships

## Key Improvements

- **Visual Design**: Professional background images, card-based layouts, hover effects
- **User Experience**: Dropdown navigation, call-to-action buttons, empty states
- **Interactivity**: Like system for posts, improved commenting
- **Responsiveness**: Mobile-friendly design with Bootstrap grid
- **Accessibility**: Proper form labels, semantic HTML

## Deployment

For production deployment:
- Set `DEBUG = False`
- Configure a production database
- Set up static and media file serving with a web server (nginx/apache)
- Use environment variables for secrets
- Consider using Django Rest Framework for API if needed
- Set up proper background image hosting or use local images

## Contributing

Feel free to contribute by adding features, fixing bugs, or improving the UI/UX.

## License

This project is open-source. Use it as you wish.