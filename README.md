# Vendor Management API (Django + DRF + JWT)

## 📌 Features
- Vendor CRUD with profile & image upload
- Service CRUD with pricing
- Booking system with:
  - Availability check
  - Auto cost calculation (10% tax + 15% commission)
  - Auto-assign user & vendor
- JWT authentication
- Admin panel for management

## ⚙️ Tech Stack
- Django 4.2
- Django REST Framework
- SimpleJWT (for authentication)
- SQLite (default, can be changed)

## 🚀 Setup Instructions
1. Clone the repo:
   ```bash
   git clone <your-repo-url>
   cd vendor_management_api
2️⃣ Create and activate a virtual environment
python -m venv .venv
# Windows PowerShell
.\.venv\Scripts\activate
3️⃣ Install dependencies
pip install -r requirements.txt

4️⃣ Apply migrations
python manage.py makemigrations
python manage.py migrate

5️⃣ Create superuser
python manage.py createsuperuser

6️⃣ Run the server
python manage.py runserver

🔑 API Endpoints
Authentication

POST /api/token/ → Get JWT access & refresh tokens

POST /api/token/refresh/ → Refresh token

Vendors

GET /api/vendors/ → List all vendors

POST /api/vendors/ → Create vendor

GET /api/vendors/{id}/ → Vendor details

Services

GET /api/services/ → List services

POST /api/services/ → Add service

Bookings

GET /api/bookings/ → List bookings

POST /api/bookings/ → Create booking (user/vendor/total auto-filled)

Reviews

GET /api/reviews/ → List reviews

POST /api/reviews/ → Add review

🔑 Example Booking Flow

Login / Register → POST /api/token/ → get JWT token

Create Vendor → POST /api/vendors/

Create Service → POST /api/services/

Create Booking → POST /api/bookings/

user, vendor, total_cost, status auto-filled

Check Booking → GET /api/bookings/

📂 Project Structure
vendor_management_api/
│── api/
│   ├── models.py        # Vendor, Service, Booking, Review, Availability
│   ├── serializers.py   # DRF serializers
│   ├── views.py         # API views
│   ├── urls.py          # API routes
│   ├── consumers.py     # WebSockets (future extension)
│   └── tasks.py         # Celery/Redis tasks (future extension)
│
│── config/
│   ├── settings.py      # Django project settings
│   ├── urls.py          # Project routes
│   └── asgi.py          # ASGI config for Channels
│
│── manage.py
│── requirements.txt
│── README.md

⚡ Future Improvements

WebSocket for real-time booking updates

Redis for caching vendor/service data

Swagger API docs

Rate limiting

Payment gateway integration

👨‍💻 Author

Tharun Abhiraj
🎓 B.Tech Production Engineering @ NIT Trichy
📊 Aspiring Data Analyst & Backend Developer

📜 License

This project is for educational purposes only.


---

✅ This is a **complete README** — good for your GitHub submission.  
When someone opens your repo, they’ll see **features, setup steps, endpoints, and structure** clearly.  

Do you want me to also create a **.gitignore** file so you don’t push `.venv`, `__
