# Medalytics 🏥

AI-powered health risk assessment platform for Diabetes, Lung Cancer, and Kidney Disease prediction.

## Features

- 🔐 Secure user authentication with JWT
- 🧠 Machine Learning models for disease risk prediction
- 🤖 AI-powered dietary recommendations (Google Gemini)
- 📊 Personal health dashboard
- 🗄️ MongoDB Atlas database
- 🎨 Modern, responsive UI

## Tech Stack

- **Backend**: FastAPI, Python 3.14
- **Database**: MongoDB Atlas (pymongo)
- **ML**: scikit-learn, joblib
- **AI**: Google Generative AI (Gemini)
- **Auth**: JWT, passlib (pbkdf2_sha256)

## Local Setup

1. **Clone the repository**:
```bash
git clone https://github.com/Puneet-26/Medalytics.git
cd Medalytics
```

2. **Install dependencies**:
```bash
pip install -r requirements.txt
```

3. **Configure environment variables**:
Create a `.env` file:
```env
SECRET_KEY=your_secret_key_here
ALGORITHM=HS256
ACCESS_TOKEN_EXPIRE_MINUTES=30
MONGO_URI=your_mongodb_connection_string
GEMINI_API_KEY=your_gemini_api_key
DIETARY_MODEL=gemini-1.5-flash
```

4. **Run the application**:
```bash
python -m backend.app.main
```

5. **Access the app**: http://localhost:8000

## Deployment

See [deployment_guide.md](deployment_guide.md) for instructions on deploying to Render, Railway, or Vercel.

## Project Structure

```
Medalytics/
├── backend/
│   ├── app/
│   │   ├── auth/          # Authentication & security
│   │   ├── common/        # Shared utilities & AI service
│   │   ├── diabetes/      # Diabetes prediction
│   │   ├── lung/          # Lung cancer prediction
│   │   ├── kidney/        # Kidney disease prediction
│   │   └── main.py        # FastAPI application
│   └── database/
│       └── mongo.py       # MongoDB connection
├── frontend/
│   ├── static/            # CSS, JS, images
│   └── templates/         # HTML templates
├── models/                # Pre-trained ML models
└── requirements.txt
```

## License

MIT License
