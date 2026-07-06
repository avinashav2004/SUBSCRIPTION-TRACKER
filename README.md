# Subscription Tracker

A comprehensive Django-based web application to manage, track, and monitor all your subscriptions in one place. Monitor expenses, track renewal dates, and generate detailed expense reports.

## Features

### Core Features
- ✅ **User Authentication** - Secure registration, login, and session management
- ✅ **Subscription Management** - Create, read, update, and delete subscriptions
- ✅ **Dashboard** - Real-time overview of your subscriptions
- ✅ **Search & Filter** - Find subscriptions by name, category, and status
- ✅ **Sorting** - Sort by cost, renewal date, and creation date
- ✅ **Reports & Analytics** - Comprehensive spending analysis with charts
- ✅ **CSV Export** - Export subscriptions and reports to CSV format

### Subscription Features
- **Categories** - Entertainment, Music, Education, Software, Cloud Services, Gaming, Productivity, Fitness, Other
- **Billing Cycles** - Monthly, Quarterly, Yearly
- **Status Tracking** - Active or Cancelled
- **Renewal Alerts** - Notifications for upcoming renewals

### User Management
- **Profile Management** - Edit personal information
- **Password Management** - Secure password change
- **Profile Settings** - Customize preferences (dark mode, email reminders)
- **Admin Panel** - Full Django admin with customizations

### Additional Features
- 📊 **Analytics Dashboard** - Visual spending breakdowns
- 🔐 **Secure Authentication** - Password hashing and validation
- 📱 **Responsive Design** - Works on desktop, tablet, and mobile
- 🎨 **Modern UI** - Bootstrap 5 with custom styling
- 📧 **Email Configuration** - Ready for reminder emails
- 📈 **Comprehensive Reports** - Monthly, quarterly, and yearly breakdowns

## Tech Stack

- **Backend**: Django 6.0.6
- **Database**: SQLite3 (can be easily switched to PostgreSQL)
- **Frontend**: HTML5, CSS3, Bootstrap 5
- **JavaScript**: Vanilla JS with Chart.js for analytics
- **Python Version**: 3.8+

## Project Structure

```
SUBSCRIPTION_TRACKER/
├── subscription_tracker/          # Main Django project settings
│   ├── __init__.py
│   ├── settings.py               # Project settings
│   ├── urls.py                   # URL routing
│   ├── asgi.py
│   └── wsgi.py
│
├── tracker/                       # Main app
│   ├── migrations/               # Database migrations
│   ├── templates/
│   │   └── tracker/              # HTML templates
│   │       ├── base.html
│   │       ├── login.html
│   │       ├── register.html
│   │       ├── dashboard.html
│   │       ├── subscription_list.html
│   │       ├── add_subscription.html
│   │       ├── edit_subscription.html
│   │       ├── subscription_detail.html
│   │       ├── delete_subscription.html
│   │       ├── reports.html
│   │       ├── profile.html
│   │       ├── update_profile.html
│   │       ├── profile_settings.html
│   │       └── change_password.html
│   ├── static/
│   │   ├── css/
│   │   │   └── style.css         # Custom styles
│   │   └── js/
│   │       └── script.js         # JavaScript utilities
│   ├── templatetags/             # Custom template filters
│   ├── models.py                 # Database models
│   ├── forms.py                  # Django forms
│   ├── views.py                  # View logic
│   ├── urls.py                   # App URL routing
│   ├── admin.py                  # Admin panel configuration
│   ├── apps.py
│   ├── signals.py                # Signal handlers
│   └── __init__.py
│
├── logs/                          # Application logs
├── db.sqlite3                     # SQLite database
├── manage.py                      # Django management script
├── requirements.txt               # Python dependencies
├── README.md                      # This file
└── .gitignore                     # Git ignore patterns
```

## Installation & Setup

### Prerequisites
- Python 3.8 or higher
- pip (Python package manager)
- Virtual environment (recommended)

### Step 1: Clone or Extract the Project

```bash
cd SUBSCRIPTION_TRACKER
```

### Step 2: Create Virtual Environment

```bash
# Windows
python -m venv venv
venv\Scripts\activate

# macOS/Linux
python3 -m venv venv
source venv/bin/activate
```

### Step 3: Install Dependencies

```bash
pip install -r requirements.txt
```

### Step 4: Run Migrations

```bash
python manage.py makemigrations
python manage.py migrate
```

### Step 5: Create Superuser

```bash
python manage.py createsuperuser
```

Follow the prompts to create an admin account.

### Step 6: Collect Static Files

```bash
python manage.py collectstatic --noinput
```

### Step 7: Run Development Server

```bash
python manage.py runserver
```

The application will be available at: `http://127.0.0.1:8000/`

## Usage

### First Time Setup

1. **Access the Application**
   - Go to `http://127.0.0.1:8000/`
   - You'll be redirected to the login page

2. **Create an Account**
   - Click "Register here"
   - Fill in your details
   - Click "Create Account"

3. **Login**
   - Use your credentials to login
   - You'll be taken to the dashboard

### Adding Subscriptions

1. Click "Add Subscription" button
2. Fill in the subscription details:
   - **Name**: Subscription name (e.g., Netflix)
   - **Provider**: Service provider (e.g., Netflix Inc.)
   - **Category**: Select category
   - **Cost**: Monthly/Quarterly/Yearly cost
   - **Billing Cycle**: How often you're charged
   - **Start Date**: When subscription started
   - **Renewal Date**: When it renews
   - **Status**: Active or Cancelled
   - **Notes**: Any additional information

3. Click "Add Subscription"

### Managing Subscriptions

- **View All**: Go to Subscriptions page
- **Search**: Use the search box to find subscriptions
- **Filter**: Filter by category or status
- **Sort**: Sort by cost, renewal date, or name
- **View Details**: Click on a subscription to see full details
- **Edit**: Update subscription information
- **Delete**: Remove subscriptions (with confirmation)

### Dashboard

The dashboard shows:
- Active subscription count
- Monthly and yearly costs
- Upcoming renewal alerts
- Recent subscriptions
- Most expensive subscriptions

### Reports

The Reports page provides:
- Total monthly and yearly spending
- Spending breakdown by category
- Most expensive subscriptions
- Number of subscriptions by category
- Export options (CSV)

### Profile Management

1. Click on your username in the navbar
2. Select "Profile" to view details
3. Click "Edit Profile" to update personal information
4. Click "Settings" to customize preferences
5. Click "Change Password" to update password

### Admin Panel

1. Go to `http://127.0.0.1:8000/admin/`
2. Login with your superuser credentials
3. Manage users and subscriptions from the admin interface

## Configuration

### Email Setup (Optional)

To enable email reminders, update `settings.py`:

```python
EMAIL_BACKEND = 'django.core.mail.backends.smtp.EmailBackend'
EMAIL_HOST = 'smtp.gmail.com'  # or your email provider
EMAIL_PORT = 587
EMAIL_USE_TLS = True
EMAIL_HOST_USER = 'your-email@gmail.com'
EMAIL_HOST_PASSWORD = 'your-password'
DEFAULT_FROM_EMAIL = 'your-email@gmail.com'
```

### Database Configuration

To use PostgreSQL instead of SQLite:

```python
# In settings.py
DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.postgresql',
        'NAME': 'subscription_tracker',
        'USER': 'postgres',
        'PASSWORD': 'your-password',
        'HOST': 'localhost',
        'PORT': '5432',
    }
}
```

## Features in Detail

### Dashboard Analytics
- Real-time subscription statistics
- Cost aggregation (monthly and yearly)
- Renewal alerts with color-coded urgency
- Quick action buttons

### Search & Filter
- Full-text search by name or provider
- Filter by category
- Filter by status (active/cancelled)
- Multiple sort options

### Reports
- Pie charts for spending by category
- Bar charts for subscription count by category
- Detailed table of expensive subscriptions
- CSV export functionality

### Security
- User authentication with password hashing
- CSRF protection
- Session management
- Admin panel access control

## API Endpoints (Available for Future Development)

- `GET /` - Home/redirect
- `POST /register/` - User registration
- `POST /login/` - User login
- `GET /logout/` - User logout
- `GET /dashboard/` - Dashboard view
- `GET /subscriptions/` - List subscriptions
- `POST /subscriptions/add/` - Add subscription
- `GET /subscriptions/<id>/` - View subscription detail
- `POST /subscriptions/<id>/edit/` - Edit subscription
- `POST /subscriptions/<id>/delete/` - Delete subscription
- `GET /reports/` - View reports
- `GET /export/subscriptions/` - Export subscriptions CSV
- `GET /export/report/` - Export expense report CSV
- `GET /profile/` - View profile
- `POST /profile/update/` - Update profile
- `POST /profile/settings/` - Update settings
- `POST /change-password/` - Change password

## Troubleshooting

### "No such table" error
```bash
python manage.py migrate
```

### Static files not loading
```bash
python manage.py collectstatic --noinput
```

### Can't login with created superuser
```bash
python manage.py createsuperuser
```

### Port 8000 already in use
```bash
python manage.py runserver 8080
```

## Production Deployment

### Important Steps Before Deploying

1. **Change DEBUG to False**
   ```python
   DEBUG = False
   ```

2. **Set ALLOWED_HOSTS**
   ```python
   ALLOWED_HOSTS = ['yourdomain.com', 'www.yourdomain.com']
   ```

3. **Use Environment Variables**
   - Store sensitive data in `.env` file
   - Use `python-decouple` to load them

4. **Use a Production Database**
   - PostgreSQL recommended
   - MySQL as alternative

5. **Use a Production Server**
   - Gunicorn or uWSGI
   - Nginx as reverse proxy

6. **Enable HTTPS**
   - Use Let's Encrypt for SSL certificates

7. **Set up Static Files**
   - Serve through CDN or Nginx

8. **Configure Email Service**
   - SendGrid, AWS SES, or similar

### Example Deployment Command (Gunicorn)
```bash
gunicorn subscription_tracker.wsgi:application --bind 0.0.0.0:8000
```

## Future Enhancements

- [ ] Email reminder notifications
- [ ] API endpoints (REST)
- [ ] Mobile app
- [ ] Payment integration
- [ ] Subscription sharing between users
- [ ] Budget alerts
- [ ] Discount tracking
- [ ] Social features
- [ ] Calendar view for renewals

## Contributing

To contribute:

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Submit a pull request

## Support

For issues or questions:
- Create an issue on GitHub
- Contact: support@example.com
- Documentation: https://docs.example.com

## License

This project is licensed under the MIT License. See LICENSE file for details.

## Authors

- **Senior Django Developer**
- Built with ❤️ using Django and Bootstrap

## Changelog

### Version 1.0.0 (Initial Release)
- Complete subscription management system
- User authentication
- Dashboard with analytics
- Reports and CSV export
- Admin panel
- Responsive design

---

**Last Updated**: June 2026

For more information, visit the [Django Documentation](https://docs.djangoproject.com/)
#   S U B S C R I P T I O N - T R A C K E R  
 