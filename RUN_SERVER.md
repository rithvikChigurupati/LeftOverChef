# How to Run the Django Website

## Quick Start

1. **Activate Virtual Environment** (PowerShell):
   ```powershell
   venv\Scripts\Activate.ps1
   ```

2. **Run Migrations** (if needed):
   ```bash
   python manage.py migrate
   ```

3. **Start Development Server**:
   ```bash
   python manage.py runserver
   ```

4. **Access the website**:
   - Open browser to: http://127.0.0.1:8000/

## Troubleshooting

### If virtual environment activation fails:
```powershell
Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser
```

### If you need to install dependencies:
```bash
pip install -r requirements.txt
```

### To create a superuser (admin access):
```bash
python manage.py createsuperuser
```

### To run on a different port:
```bash
python manage.py runserver 8080
```

## Available URLs

- Home: `/`
- Pantry: `/dashboard/pantry/`
- Messages: `/dashboard/messages/`
- Profile: `/auth/profile/`
- Admin Panel: `/admin/` (requires superuser)

