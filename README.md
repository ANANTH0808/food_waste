# FeedForward — Food Waste Management Platform

A web application that connects food donors with NGOs to reduce food waste and help communities in need. Donors can list surplus food, and NGOs can browse and request it before it goes to waste.

---

## Why I Built This

Food waste is a massive problem — tonnes of usable food gets thrown away every day while people go hungry. This project is my attempt to address that gap at a local level. I wanted to build something that's actually useful, not just another CRUD demo.

---

## Features

- **Role-based accounts** — separate flows for Donors and NGOs
- **Food listings** — donors post surplus food with quantity, type, location, and expiry time
- **Food search & filter** — NGOs can search by name and filter by vegetarian/non-vegetarian
- **Request system** — NGOs request food; donors accept or reject with a single click
- **Pickup notes** — NGOs can add a note when requesting (e.g., pickup time)
- **Donor dashboard with stats** — tracks available, requested, and donated counts
- **NGO dashboard** — overview of pending and accepted requests
- **Request history** — NGOs can see all their past requests and their status
- **Email notifications** — donors get notified when food is requested; NGOs when requests are accepted
- **Profile management** — users can update their contact and organisation details
- **Admin panel** — full Django admin support for managing all data

---

## Tech Stack

| Layer     | Technology                          |
|-----------|-------------------------------------|
| Backend   | Python 3.11, Django 4.2             |
| Database  | SQLite (development), MySQL-ready   |
| Frontend  | Bootstrap 5.3, Bootstrap Icons      |
| CSS       | Custom CSS (green theme, animations)|
| Auth      | Django built-in auth (custom model) |
| Email     | Django console backend (dev)        |
| Deploy    | Whitenoise for static files         |

---

## Project Structure

```
foodwaste/
├── accounts/           # Custom user model, auth views
│   ├── models.py
│   ├── views.py
│   ├── forms.py
│   ├── urls.py
│   └── tests.py
├── food/               # Food listings, dashboards
│   ├── models.py
│   ├── views.py
│   ├── forms.py
│   ├── urls.py
│   └── tests.py
├── requests/           # Food request logic
│   ├── models.py
│   ├── views.py
│   ├── urls.py
│   └── tests.py
├── templates/          # All HTML templates
│   ├── base.html
│   ├── home.html
│   ├── accounts/
│   ├── food/
│   └── requests/
├── static/
│   └── css/main.css    # Custom stylesheet
├── foodwaste/          # Django project config
│   ├── settings.py
│   └── urls.py
├── requirements.txt
├── .gitignore
└── manage.py
```

---

## Demo Credentials

> Load sample data first: `python manage.py seed_data`

| Role  | Username     | Password  | What to explore                                |
|-------|--------------|-----------|------------------------------------------------|
| Admin | admin_demo   | Admin@123 | `/admin/` — manage all users, food, requests   |
| Donor | user_demo    | User@123  | Add food, view listings, accept/reject requests|
| NGO   | hope_ngo     | Demo@1234 | Browse food, send requests, track history      |

Extra demo accounts (all use `Demo@1234`):
- Donors: `ramesh_foods`, `priya_kitchen`, `suresh_caterers`
- NGO: `feed_india`

---

## Sample Data

Running `python manage.py seed_data` loads:

**8 Food Listings:**

| Food | Donor | Servings | Type | Status |
|---|---|---|---|---|
| Veg Biryani | user_demo | 25 | Veg | Available |
| Chapati & Dal Tadka | ramesh_foods | 30 | Veg | Available |
| Sandwich Platter | priya_kitchen | 40 | Veg | Available |
| Chicken Biryani | suresh_caterers | 15 | Non-Veg | Available |
| Paneer Butter Masala + Rice | ramesh_foods | 12 | Veg | Available |
| Mixed Vegetable Pulao | priya_kitchen | 50 | Veg | Requested |
| Idli & Sambar | suresh_caterers | 100 | Veg | Donated |
| Mutton Curry | user_demo | 8 | Non-Veg | Donated |

**3 Requests:**

| Food | NGO | Status |
|---|---|---|
| Mixed Vegetable Pulao | hope_ngo | Pending |
| Idli & Sambar | hope_ngo | Accepted |
| Mutton Curry | feed_india | Accepted |

For a full manual testing checklist, see [TESTING.md](TESTING.md).

---

## Getting Started

### Prerequisites
- Python 3.10 or 3.11
- pip

### Setup

```bash
# 1. Clone the repository
git clone https://github.com/your-username/feedforward.git
cd feedforward

# 2. Create and activate a virtual environment
python -m venv venv
source venv/bin/activate        # Linux / macOS
venv\Scripts\activate           # Windows

# 3. Install dependencies
pip install -r requirements.txt

# 4. Apply database migrations
python manage.py migrate

# 5. Load demo data (users + food listings + requests)
python manage.py seed_data

# 6. Run the development server
python manage.py runserver
```

Open `http://127.0.0.1:8000/` in your browser.

---

## Sample Data (for testing)

### Donor account
| Field    | Value              |
|----------|--------------------|
| Username | `ramesh_donor`     |
| Email    | `ramesh@gmail.com` |
| Role     | Donor              |
| Phone    | `9876543210`       |
| Address  | `12 Anna Nagar, Chennai` |

### NGO account
| Field             | Value                 |
|-------------------|-----------------------|
| Username          | `hope_foundation`     |
| Email             | `hope@ngo.org`        |
| Role              | NGO                   |
| Organization Name | `Hope Foundation`     |
| Phone             | `9876543211`          |

### Sample food listing
| Field           | Value                          |
|-----------------|--------------------------------|
| Food Name       | Veg Biryani                    |
| Quantity        | 25 servings                    |
| Type            | Vegetarian                     |
| Prepared At     | Today 12:00 PM                 |
| Best Before     | Today 8:00 PM                  |
| Pickup Location | 12 Anna Nagar, Chennai - 600040 |

---

## Testing

This project uses **manual testing** with realistic demo data.

```bash
# Load all demo data
python manage.py seed_data

# Verify Django setup is healthy
python manage.py check
```

See [TESTING.md](TESTING.md) for the full manual testing guide covering:
- Authentication (login, register, logout edge cases)
- Donor flow (add food, delete, accept/reject requests)
- NGO flow (browse, search/filter, request food, history)
- Profile update
- Admin panel
- Mobile responsiveness checklist
- Edge cases (XSS, SQL injection, empty fields)

---

## Deployment (Render)

1. Push your code to GitHub
2. Create a new **Web Service** on [render.com](https://render.com)
3. Set these environment variables in the Render dashboard:
   ```
   SECRET_KEY=your-secret-key-here
   DEBUG=False
   ALLOWED_HOSTS=your-app-name.onrender.com
   ```
4. Build command: `pip install -r requirements.txt && python manage.py migrate`
5. Start command: `gunicorn foodwaste.wsgi`

Add `gunicorn` to `requirements.txt` before deploying:
```
gunicorn==21.2.0
```

---

## Switching to MySQL

Update `DATABASES` in `settings.py`:
```python
DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.mysql',
        'NAME': 'feedforward_db',
        'USER': 'your_db_user',
        'PASSWORD': 'your_db_password',
        'HOST': 'localhost',
        'PORT': '3306',
    }
}
```
Install the MySQL driver:
```bash
pip install mysqlclient
```

---

## Future Improvements

- Add food images (photo upload per listing)
- Map view showing pickup locations
- SMS notifications via Twilio
- Donor leaderboard / impact stats
- Mobile app (React Native)

---

## Author

**[Your Name]** — Computer Science student, passionate about building tech for social good.

- GitHub: [github.com/your-username](https://github.com/your-username)
- LinkedIn: [linkedin.com/in/your-profile](https://linkedin.com/in/your-profile)

This is a portfolio project built to demonstrate full-stack Django development skills. Feedback and contributions are welcome!

---

## License

MIT License — feel free to use and modify for your own learning.
