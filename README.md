# Django Expense Tracker

A complete web application for tracking personal expenses built with Django, featuring user authentication, category management, expense tracking, and data visualization with Chart.js.

## Features

- ✅ User Registration and Authentication
- ✅ Secure login/logout with Django's built-in auth system
- ✅ Category Management (create custom expense categories)
- ✅ Expense Tracking (add, view, delete expenses)
- ✅ Dashboard with monthly totals and category breakdown
- ✅ Interactive Charts (Pie chart for categories, Bar chart for monthly trends)
- ✅ Expense filtering by category, month, and year
- ✅ Responsive Bootstrap UI
- ✅ CSRF protection and security best practices

## Project Structure

```
expense_tracker/
│
├── accounts/              # User authentication app
│   ├── forms.py          # Registration form
│   ├── views.py          # Login/Register views
│   └── urls.py           # Authentication URLs
│
├── expenses/             # Main expenses app
│   ├── models.py         # Category and Expense models
│   ├── forms.py          # Category and Expense forms
│   ├── views.py          # Dashboard, CRUD views
│   ├── urls.py           # Expense URLs
│   └── admin.py          # Admin configuration
│
├── templates/            # HTML templates
│   ├── base.html         # Base template
│   ├── accounts/         # Auth templates
│   └── expenses/         # Expense templates
│
├── static/               # Static files (CSS, JS, images)
├── expense_tracker/      # Project settings
│   ├── settings.py       # Django settings
│   ├── urls.py           # Main URL configuration
│   └── wsgi.py           # WSGI config
│
├── db.sqlite3            # SQLite database (created after migrations)
├── manage.py             # Django management script
└── requirements.txt      # Python dependencies
```

## Installation & Setup

### Prerequisites

- Python 3.8 or higher
- pip (Python package installer)

### Step 1: Install Python Dependencies

Open your terminal/command prompt in the project directory and run:

```bash
pip install -r requirements.txt
```

This will install:
- Django (latest stable version)
- Pillow (for image handling, if needed)

### Step 2: Run Database Migrations

Create the database tables by running:

```bash
python manage.py makemigrations
python manage.py migrate
```

This will:
- Create migration files for your models
- Apply migrations to create database tables

### Step 3: Create a Superuser (Optional)

Create an admin account to access Django admin panel:

```bash
python manage.py createsuperuser
```

Follow the prompts to enter username, email, and password.

### Step 4: Run the Development Server

Start the Django development server:

```bash
python manage.py runserver
```

The server will start at `http://127.0.0.1:8000/`

### Step 5: Access the Application

1. Open your browser and go to: `http://127.0.0.1:8000/`
2. You'll see the login page
3. Click "Register here" to create a new account
4. After registration, login with your credentials
5. You'll be redirected to the dashboard

## Usage Guide

### 1. Create Categories

Before adding expenses, create categories:
- Go to **Categories** in the navigation menu
- Enter a category name (e.g., "Food", "Transport", "Entertainment")
- Click "Create Category"

### 2. Add Expenses

- Click **Add Expense** in the navigation
- Select a category
- Enter the amount (must be greater than 0)
- Select the date
- Optionally add a description
- Click "Add Expense"

### 3. View Dashboard

The dashboard shows:
- **Total Expenses** for the current month
- **Category Breakdown** (pie chart)
- **Monthly Trends** (bar chart for last 6 months)
- **Category Summary** table
- **Recent Expenses** list

### 4. View All Expenses

- Click **All Expenses** in the navigation
- Filter by category, month, or year
- Delete expenses using the delete button

## Models

### Category Model
- `user`: ForeignKey to User (each user has their own categories)
- `name`: CharField (category name)
- `created_at`: DateTimeField (auto)

### Expense Model
- `user`: ForeignKey to User (each user sees only their expenses)
- `category`: ForeignKey to Category
- `amount`: DecimalField (min value: 0.01)
- `date`: DateField
- `description`: TextField (optional)
- `created_at`: DateTimeField (auto)

## Security Features

- ✅ CSRF protection on all forms
- ✅ `@login_required` decorator on protected views
- ✅ User-specific data filtering (users only see their own data)
- ✅ Form validations (amount > 0, required fields)
- ✅ Django messages framework for user feedback

## Technologies Used

- **Backend**: Django 4.2+
- **Database**: SQLite (development)
- **Frontend**: HTML, CSS, Bootstrap 5.3
- **Charts**: Chart.js 4.4
- **Icons**: Bootstrap Icons

## Django ORM Queries Used

- `Sum()` aggregation for monthly totals
- `values()` + `annotate()` for category-wise totals
- `filter()` for user-specific and date-based queries
- `order_by()` for sorting expenses

## Troubleshooting

### Issue: "No module named 'django'"
**Solution**: Make sure you've installed dependencies:
```bash
pip install -r requirements.txt
```

### Issue: "Table doesn't exist"
**Solution**: Run migrations:
```bash
python manage.py makemigrations
python manage.py migrate
```

### Issue: "Template not found"
**Solution**: Check that `templates` directory exists and `TEMPLATES` setting in `settings.py` includes the templates directory.

### Issue: Charts not showing
**Solution**: 
- Check browser console for JavaScript errors
- Ensure Chart.js CDN is loaded (check network tab)
- Verify data is being passed correctly from Django to JavaScript

## Development Notes

- The app uses Django's built-in User model for authentication
- SQLite is used for development (change to PostgreSQL/MySQL for production)
- Static files are served via CDN (Bootstrap, Chart.js)
- All views use function-based views
- Forms include proper validation and Bootstrap styling

## Next Steps (Optional Enhancements)

- Add expense editing functionality
- Add budget limits per category
- Export expenses to CSV/PDF
- Add expense search functionality
- Add recurring expenses
- Add expense tags
- Implement pagination for expense lists

## License

This project is open source and available for educational purposes.

---

**Happy Expense Tracking! 💰**

