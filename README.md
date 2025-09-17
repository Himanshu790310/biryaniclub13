# Biryani Club Deployment Package

## Quick Setup Instructions

1. Upload and extract this package to your server
2. Copy .env.example to .env and update with your settings
3. Install Python dependencies: `pip install -r requirements.txt`
4. Run migration script: `python migrate_timezone_data.py`
5. Start the application: `python main.py`

## Production Setup

For production deployment with Gunicorn:
```bash
pip install gunicorn
gunicorn --bind 0.0.0.0:5000 --workers 3 app:app
```

## Default Login Credentials
- Admin: username=admin, password=admin123
- Delivery: username=delivery, password=delivery123

**Important**: Change these credentials after first login!

## Requirements
- Python 3.8+
- SQLite (included with Python)
- All dependencies listed in requirements.txt

## Support
For deployment assistance, contact support.
