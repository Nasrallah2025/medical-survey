# Medical Survey Application - ENT Specialists in Saudi Arabia

## Overview
This is a medical survey application designed to gather information from ENT (Ear, Nose, and Throat) specialists in Saudi Arabia about nasal congestion treatment preferences and market potential for Polydexa nasal spray product.

## Features
- **Registration Form**: Collects doctor's name, phone, email, city, and hospital
- **11-Question Survey**: Comprehensive questions about ENT practice and treatment preferences
- **Database Storage**: SQLite database for persistent data storage
- **Data Export**: Export responses to Excel/CSV format
- **Responsive Design**: Works on desktop and mobile devices

## Technology Stack
- **Backend**: Flask (Python 3.11)
- **Database**: SQLite with SQLAlchemy ORM
- **Frontend**: HTML, CSS, JavaScript
- **Deployment**: Railway (Platform as a Service)

## Project Structure
```
survey_railway_clean/
├── src/
│   ├── main.py              # Main Flask application
│   ├── database/
│   │   └── db.py           # Database configuration
│   ├── models/
│   │   ├── user.py         # User model
│   │   └── survey_response.py  # Survey response model
│   ├── routes/
│   │   ├── user.py         # User registration routes
│   │   └── survey.py       # Survey submission and export routes
│   └── static/
│       └── index.html      # Frontend interface
├── requirements.txt         # Python dependencies
├── Procfile                # Railway deployment configuration
├── railway.json            # Railway build settings
└── runtime.txt             # Python version specification
```

## API Endpoints

### 1. Submit Survey Response
**POST** `/api/survey/submit`

**Request Body:**
```json
{
  "name": "Dr. Ahmed",
  "phone": "+966501234567",
  "email": "ahmed@example.com",
  "city": "Riyadh",
  "hospital": "King Fahad Hospital",
  "q1": "More than 20 years",
  "q2": "More than 50 patients per week",
  ...
}
```

**Response:**
```json
{
  "success": true,
  "message": "Survey submitted successfully"
}
```

### 2. View All Responses (JSON)
**GET** `/api/survey/responses`

**Response:**
```json
{
  "total": 10,
  "responses": [
    {
      "id": 1,
      "name": "Dr. Ahmed",
      "email": "ahmed@example.com",
      ...
    }
  ]
}
```

### 3. Export Responses
**GET** `/api/survey/export?format=excel`
**GET** `/api/survey/export?format=csv`

Downloads the responses in the specified format.

## Local Development

### Prerequisites
- Python 3.11+
- pip

### Installation
```bash
# Install dependencies
pip install -r requirements.txt

# Run the application
python src/main.py
```

The application will be available at `http://localhost:5000`

## Deployment on Railway

### Method 1: Via GitHub (Recommended)
1. Create a new GitHub repository
2. Upload the contents of `survey_railway_clean` folder (not the folder itself)
3. Go to Railway.app and create a new project
4. Select "Deploy from GitHub repo"
5. Choose your repository
6. Railway will automatically detect the Flask app and deploy it
7. Generate a domain in Settings → Networking

### Method 2: Via Railway CLI
```bash
# Login to Railway
railway login

# Initialize project
railway init

# Deploy
railway up
```

## Environment Variables
Railway automatically sets the `PORT` environment variable. No additional configuration needed.

## Database
The application uses SQLite for data storage. The database file is automatically created on first run at `src/database/app.db`.

For production with high traffic (>10,000 responses), consider migrating to PostgreSQL.

## Survey Questions
The survey includes 11 questions covering:
1. Years of experience in ENT specialty
2. Number of patients per week
3. Percentage of patients with nasal congestion
4. Most common causes of nasal congestion
5. Current treatment approaches
6. Preferred nasal spray types
7. Antibiotic + corticosteroid + decongestant combination usage
8. Polydexa product awareness
9. Interest in trying Polydexa
10. Important factors when choosing nasal spray
11. Preferred information channels

## Data Privacy
- All data is stored securely in the database
- No personal data is shared with third parties
- Data is only accessible via authenticated API endpoints

## Support
For issues or questions, please contact: nasrallah73@gmail.com

## License
Proprietary - All rights reserved

