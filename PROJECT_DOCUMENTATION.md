# HealthBridge — Clinical AI Diagnostic Platform

> Screen Smart. Act Fast. Stay Healthy.

**Project Goal**: Build an intelligent healthcare platform using AI/ML to analyze medical images and symptoms, providing quick preliminary diagnoses and risk assessments. It connects patients, doctors, and an AI medical assistant in a unified system.

---

## 📋 Table of Contents

1. [System Architecture](#system-architecture)
2. [Key Components](#key-components)
3. [How Medical Analysis Works](#how-medical-analysis-works)
4. [User Roles & Workflows](#user-roles--workflows)
5. [Medical Tests & Analysis](#medical-tests--analysis)
6. [API Structure](#api-structure)
7. [Risk Assessment System](#risk-assessment-system)
8. [Monitoring & Follow-up](#monitoring--follow-up)

---

## 🏗️ System Architecture

HealthBridge is a **3-tier web application**:

```
┌─────────────────────────────────────────────────────────────┐
│  Frontend (React + Vite)                                    │
│  - Patient Dashboard                                         │
│  - Doctor Dashboard                                          │
│  - Admin Dashboard                                           │
│  - AI Chat Assistant                                         │
└─────────────────────────────────────────────────────────────┘
                           ↓ (HTTP/REST)
┌─────────────────────────────────────────────────────────────┐
│  Backend API (FastAPI - Python)                             │
│  - Authentication & Authorization                           │
│  - Medical Image Analysis                                   │
│  - ML Model Inference                                       │
│  - Symptom Checking                                         │
│  - Doctor Review System                                     │
│  - Chat Management                                          │
└─────────────────────────────────────────────────────────────┘
                           ↓
┌─────────────────────────────────────────────────────────────┐
│  Database (MongoDB) + ML Models (TensorFlow, PyTorch)       │
│  Storage (Cloudinary for images)                            │
│  AI Inference (Groq LLM)                                    │
└─────────────────────────────────────────────────────────────┘
```

### Key Technologies:
- **Backend**: FastAPI (async Python web framework)
- **Frontend**: React 18 + Tailwind CSS
- **Database**: MongoDB (stores users, reports, messages)
- **ML Frameworks**: TensorFlow, PyTorch, scikit-learn
- **Image Storage**: Cloudinary
- **AI Assistant**: Groq API (LLM for recommendations)

---

## 🔑 Key Components

### 1. **Authentication System** (`auth/`)
- User registration & login
- Role-based access control (Patient, Doctor, Admin)
- JWT tokens for secure API access
- Password hashing with bcrypt

### 2. **Medical Analysis Engine** (`services/ml/`)
- **ECG Analysis**: Detects heart abnormalities from electrocardiogram CSV files
- **X-Ray Analysis**: Identifies chest diseases from X-ray images
- **CT Scan Analysis**: Detects anomalies in CT scan images
- **Skin Disease Classification**: Identifies skin lesions and conditions

### 3. **Symptom Checker** (`services/ml/symptoms.py`)
- Questionnaire-based diagnosis
- Predicts diseases from symptoms

### 4. **Doctor-Patient Communication**
- Doctors view patient analysis results
- Send medical advice and recommendations
- Patient messaging system

### 5. **Chat Assistant** (`services/groq_service.py`)
- AI-powered medical advice
- Real-time conversation with context

---

## 🏥 How Medical Analysis Works

### **Step-by-Step Flow**

```
Patient Uploads Medical Data (Image/CSV/Symptoms)
                    ↓
Backend Receives File
                    ↓
Preprocess Data (normalize, filter, resize)
                    ↓
Run ML Model Inference (Ensemble of Multiple Models)
                    ↓
Generate Visualization (GradCAM - shows what model focused on)
                    ↓
Compute Risk Score (0-100) & Risk Level (Low/Moderate/High)
                    ↓
Generate AI Recommendation (via Groq LLM)
                    ↓
Store Report in Database
                    ↓
Return Results to Patient
                    ↓
Notify Doctors for Review
```

---

## 📊 Medical Tests & Analysis

### **1. ECG (Electrocardiogram) Analysis**

**What is ECG?**
- Records electrical activity of the heart
- Uploaded as a **CSV file** (time-series signal, 360 Hz sampling rate)
- Used to detect heart rhythm problems and cardiac diseases

**How it Works:**
```
CSV File Input (ECG Signal)
        ↓
Preprocessing:
  - Band-pass filter (0.5-45 Hz) to remove noise
  - Notch filter (50 Hz) to remove power line interference
  - Normalize signal (mean=0, std=1)
        ↓
3 Models (Ensemble):
  - ResNet-based model (45% weight)
  - Inception model (35% weight)
  - Transformer model (20% weight)
        ↓
Output Predictions:
  - Normal
  - Supraventricular arrhythmia
  - Ventricular arrhythmia
  - Conduction Disorder
  - Myocardial Infarction
  - Left Ventricular Hypertrophy
  - Ischemia/ST-T changes
  - Atrial Fibrillation
        ↓
Display Visualizations:
  - Waveform chart showing ECG signal
  - Confidence percentages for each condition
```

**Example Output:**
```json
{
  "test_type": "ecg",
  "prediction": "Atrial Fibrillation",
  "confidence": 0.92,
  "risk_level": "high",
  "risk_score": 88,
  "details": {
    "model_votes": {
      "resnet": "Atrial Fibrillation",
      "inception": "Atrial Fibrillation",
      "transformer": "Atrial Fibrillation"
    }
  }
}
```

---

### **2. X-Ray Analysis**

**What is X-Ray?**
- Medical imaging of the chest
- Uploaded as **JPEG/PNG image** (224×224 pixels)
- Detects pneumonia, cardiomegaly, edema, etc.

**How it Works:**
```
Image Upload (JPEG/PNG)
        ↓
Image Preprocessing:
  - Resize to 224×224 pixels
  - Normalize using ImageNet standards
        ↓
3 Models (Ensemble):
  - DenseNet121 (multi-label classifier)
  - ResNet50 (multi-label classifier)
  - Vision Transformer (ViT-Base)
        ↓
Multi-label Output (Each condition gets a confidence):
  - No Finding
  - Cardiomegaly (enlarged heart)
  - Edema (fluid buildup)
  - Consolidation (lung infection)
  - Pneumonia
  - Atelectasis (collapsed lung)
        ↓
GradCAM Visualization:
  - Highlights regions in image that triggered diagnosis
  - Shows model's "attention areas"
        ↓
Store Image + GradCAM to Cloudinary
```

**Example Output:**
```json
{
  "test_type": "xray",
  "prediction": "Pneumonia",
  "confidence": 0.87,
  "risk_level": "high",
  "risk_score": 82,
  "details": {
    "all_predictions": {
      "No Finding": 0.05,
      "Cardiomegaly": 0.02,
      "Pneumonia": 0.87,
      "Consolidation": 0.65
    }
  },
  "gradcam_image": "base64_encoded_visualization"
}
```

---

### **3. CT Scan Analysis**

**What is CT Scan?**
- 3D cross-sectional imaging
- Uploaded as **PNG image** (16×16 pixels for processing)
- Uses **Anomaly Detection** instead of classification

**How it Works:**
```
CT Scan Image Upload
        ↓
Resize to 16×16 (256 features)
        ↓
Preprocessing:
  - Convert to grayscale
  - Normalize pixel values (0-1)
  - Flatten to 256-dimensional vector
        ↓
Pipeline (IsolationForest + PCA):
  1. Scaler: Standardize features
  2. PCA: Reduce to 50 dimensions (principal components)
  3. IsolationForest: Detect anomalies
        ↓
Output:
  - Anomaly Score (0-1, higher = more abnormal)
  - Prediction: "Normal" or "Anomaly Detected"
  - Risk Score based on anomaly magnitude
```

**Key Difference from X-Ray/ECG:**
- CT uses **unsupervised anomaly detection** (not trained on specific diseases)
- Can detect any unusual pattern, not just known conditions
- Useful for rare diseases or atypical presentations

**Example Output:**
```json
{
  "test_type": "ct",
  "prediction": "Anomaly Detected",
  "confidence": 0.78,
  "anomaly_score": 0.78,
  "risk_level": "high",
  "risk_score": 78,
  "details": {
    "isolation_forest_label": -1,
    "anomaly_score": 0.78,
    "decision_function_raw": -0.5234
  }
}
```

---

### **4. Skin Disease Classification**

**What is Skin Disease Analysis?**
- Classified image analysis of skin lesions
- Uploaded as **JPEG/PNG** (256×256 pixels)
- 7-class classification

**How it Works:**
```
Skin Lesion Image Upload
        ↓
Image Preprocessing:
  - Resize to appropriate size (224-380 pixels depending on model)
  - Normalize using ImageNet standards
        ↓
Ensemble of Models:
  - Multiple EfficientNet variants (B0, B1, B2, B3, B4)
  - ResNet50 model
  - Voting/averaging across all models
        ↓
Output Classifications:
  - akiec: Actinic Keratosis (pre-cancerous)
  - bcc: Basal Cell Carcinoma
  - bkl: Benign Keratosis
  - df: Dermatofibroma (benign)
  - mel: Melanoma (dangerous)
  - nv: Melanocytic Nevi (common mole)
  - vasc: Vascular Lesion

        ↓
Risk Determination:
  - mel, bcc, akiec = HIGH RISK
  - Others = LOW/MODERATE RISK
```

**Example Output:**
```json
{
  "test_type": "skin",
  "prediction": "Melanoma",
  "confidence": 0.91,
  "risk_level": "high",
  "risk_score": 89,
  "details": {
    "class_confidences": {
      "akiec": 0.02,
      "bcc": 0.01,
      "bkl": 0.02,
      "df": 0.01,
      "mel": 0.91,
      "nv": 0.02,
      "vasc": 0.01
    }
  }
}
```

---

### **5. Symptom Checker (Overall Disease Checkup)**

**What is Symptom Checker?**
- Questionnaire-based preliminary diagnosis
- Uses patient's reported symptoms to predict diseases
- Not image-based, uses ML classification on symptom patterns

**How it Works:**
```
Patient Answers Questionnaire:
  - Age, Sex, Smoking history
  - Chest pain (yes/no, radiating?, type?)
  - Palpitations (none/regular/irregular/slow?)
  - Breathing problems (none/dyspnea/worse lying down?)
  - Cough (none/dry/with blood?)
  - Leg swelling
  - Fever
  - Skin lesions
  - Sun exposure
  - Systemic symptoms (fatigue, weight loss)
        ↓
Feature Mapping:
  - Convert categorical answers to numerical features
  - Create binary features for each symptom
  - Example: [age=45, sex=0, smoking=1, chest_pain=1, ...]
        ↓
ML Model Prediction:
  - Trained model (XGBoost/LightGBM) on symptom patterns
  - Outputs disease probability
        ↓
Possible Predictions:
  - Heart Failure
  - Myocardial Infarction
  - Pneumonia
  - COPD
  - Asthma
  - Hypertension
  - Melanoma
  - And many others...
        ↓
Risk Scoring:
  - HIGH RISK: MI, Pneumonia, Heart Failure
  - MODERATE RISK: Hypertension, Asthma
  - LOW RISK: Minor conditions
```

**Example Flow:**
```
Patient Input:
  - Age: 55, Sex: Male
  - Chest pain: Yes (radiating to arm)
  - Palpitations: Irregular
  - Shortness of breath: Yes
  - Fever: No
  - Cough: No

Model Output:
  "prediction": "Heart Failure",
  "confidence": 0.78,
  "risk_level": "high",
  "risk_score": 74
```

---

## 👥 User Roles & Workflows

### **Patient Workflow**

```
1. Register Account
   ├─ Basic info: name, email, password
   ├─ Medical info: DOB, blood type, address
   └─ Emergency contact

2. Upload Medical Data
   ├─ ECG: Upload CSV file
   ├─ X-Ray: Upload PNG/JPEG
   ├─ CT Scan: Upload PNG/JPEG
   ├─ Skin Image: Upload PNG/JPEG
   └─ Symptoms: Answer questionnaire

3. View Analysis Results
   ├─ Prediction & Confidence
   ├─ Risk Score (0-100)
   ├─ Risk Level (Low/Moderate/High)
   ├─ Visualization (GradCAM for images)
   └─ AI Recommendation

4. Access Medical History
   ├─ View all past reports
   ├─ Compare trends
   └─ Download results

5. Chat with AI Assistant
   ├─ Ask health questions
   ├─ Get personalized advice
   └─ Medical information

6. Receive Doctor Messages
   ├─ View doctor reviews
   ├─ Receive recommendations
   └─ Schedule follow-ups
```

### **Doctor Workflow**

```
1. Register as Doctor
   ├─ Specialty: Cardiology, Radiology, etc.
   ├─ License number
   ├─ Hospital/Clinic
   └─ Experience

2. View Patient List
   ├─ Sorted by risk score (highest first)
   ├─ Search by name/ID/email
   ├─ View total reports per patient
   └─ See last test date

3. Review Patient Results
   ├─ View detailed analysis report
   ├─ See all historical tests
   ├─ Compare previous results
   └─ Access medical profile

4. Send Recommendations
   ├─ Write clinical advice
   ├─ Link to specific report
   ├─ Send to patient inbox
   └─ Track follow-ups

5. Monitor High-Risk Patients
   ├─ Filter by risk level
   ├─ Get notifications
   └─ Priority queue
```

### **Admin Workflow**

```
1. Dashboard Overview
   ├─ Total users, patients, doctors
   ├─ System health metrics
   ├─ Test counts by type
   └─ Error logs

2. User Management
   ├─ Approve/reject new doctors
   ├─ Manage user accounts
   ├─ View activity logs
   └─ Generate reports

3. System Configuration
   ├─ Manage API keys
   ├─ Configure ML models
   └─ Monitor server health
```

---

## 🔗 API Structure

### **Base URL**
```
http://localhost:8000/api
```

### **Authentication Endpoints**
```
POST   /auth/register          → Create new account
POST   /auth/login             → Get JWT token
GET    /auth/me                → Get current user profile
```

### **Medical Analysis Endpoints**
```
POST   /analyze/ecg            → Upload & analyze ECG (CSV)
POST   /analyze/xray           → Upload & analyze X-Ray (JPEG/PNG)
POST   /analyze/ct             → Upload & analyze CT Scan (PNG)
POST   /analyze/skin           → Upload & analyze Skin image (PNG)
POST   /analyze/symptoms       → Analyze symptoms (questionnaire)
```

### **History & Reports**
```
GET    /history                → Get all patient's reports
GET    /history/{report_id}    → Get specific report details
DELETE /history/{report_id}    → Delete a report
```

### **Doctor Access**
```
GET    /doctor/patients        → List all patients (sorted by risk)
GET    /doctor/patients/search → Search for patient
GET    /doctor/patient/{id}    → View patient details
POST   /doctor/message         → Send recommendation to patient
```

### **Chat & Messaging**
```
POST   /chat                   → Send message to AI assistant
GET    /chat/patient/messages  → Get doctor messages
GET    /chat/patient/unread-count → Count unread messages
```

### **Health Profile**
```
GET    /health-profile         → Get user's health data
PUT    /health-profile         → Update health data
```

---

## 📊 Risk Assessment System

### **How Risk Score is Calculated (0-100)**

The risk score combines:
1. **Disease Severity** (what disease was found?)
2. **Model Confidence** (how sure is the AI?)
3. **Test Type** (ECG, X-Ray, CT, Skin)

### **Risk Categories**

| Score Range | Level    | Action                          |
|-------------|----------|--------------------------------|
| 0-30       | Low      | Monitor, routine check-ups      |
| 31-60      | Moderate | Consult doctor, further tests   |
| 61-100     | High     | Urgent medical attention        |

### **Disease Risk Mapping**

**HIGH RISK CONDITIONS** (automatically get 60-100 score):
- X-Ray: Pneumonia, Cardiomegaly, Edema, Consolidation
- ECG: MI, Atrial Fibrillation, Ventricular issues, Ischemia
- Skin: Melanoma (mel), Basal Cell Carcinoma (bcc), Actinic Keratosis (akiec)

**MODERATE RISK CONDITIONS** (30-60 score):
- ECG: Hypertrophy, Supraventricular
- Skin: BKL, Dermatofibroma

**LOW RISK CONDITIONS** (0-30 score):
- All normal/benign findings

### **Example Calculations**

```
Example 1: Normal X-Ray
  Base score for "No Finding" = 0
  Confidence = 0.95
  Final score = 0.95 × 25 = 23 → Level: LOW

Example 2: High-confidence Pneumonia
  Base score for high-risk = 60
  Confidence = 0.87
  Final score = 60 + (0.87 × 40) = 95 → Level: HIGH

Example 3: CT Anomaly
  Anomaly score = 0.75 (75% anomalous)
  Risk score = 75 → Level: HIGH

Example 4: Mild ECG abnormality
  Moderate risk condition
  Confidence = 0.65
  Final score = 30 + (0.65 × 30) = 50 → Level: MODERATE
```

---

## 🔍 Monitoring & Follow-up System

### **How Monitoring Works**

1. **Report Storage**
   - Every analysis is saved to MongoDB
   - Links test type, prediction, confidence, risk score
   - Stores timestamps and medical images

2. **Historical Comparison**
   - Patient can view trends over time
   - Doctor can compare consecutive tests
   - Detect improvement or deterioration

3. **Doctor Notifications**
   - High-risk reports trigger notifications
   - Doctors see patient priority queue
   - Can filter by risk level

4. **Patient Alerts**
   - High-risk results shown prominently
   - Recommendations displayed immediately
   - AI chat provides additional context

5. **Follow-up Messages**
   - Doctors send recommendations
   - Stored in patient's message inbox
   - Persistent history for continuity of care

### **Monitoring Dashboard**

**Patient's Monitoring View:**
- Timeline of all tests
- Risk score trends (graph)
- Comparison of results
- Doctor recommendations
- Messages from healthcare team

**Doctor's Monitoring View:**
- Patient risk matrix
- Last test for each patient
- Quick access to high-risk cases
- Ability to send follow-up messages
- Track treatment progression

---

## 🎯 Overall Disease Checkup Process

### **Complete Workflow**

```
Patient Initiates Checkup
         ↓
Choose Analysis Type:
  ├─ Upload Medical Image (ECG/X-Ray/CT/Skin)
  └─ Answer Symptom Questionnaire
         ↓
AI Analysis Performed
         ↓
Results Generated:
  ├─ Prediction (disease name)
  ├─ Confidence (0-100%)
  ├─ Risk Score (0-100)
  ├─ Risk Level (Low/Moderate/High)
  ├─ Visualization (where applicable)
  └─ AI Recommendation
         ↓
Report Saved to Database
         ↓
Doctor Notified (if high risk)
         ↓
Patient Views Results
         ↓
Patient Can:
  ├─ Chat with AI for more info
  ├─ Wait for doctor review
  ├─ View medical history
  └─ Download report
         ↓
Doctor Reviews & Sends Recommendation
         ↓
Patient Receives Doctor's Advice
         ↓
Follow-up Appointments Scheduled
```

---

## 🚀 Getting Started

### **Backend Setup**
```bash
cd backend
python -m venv venv
venv\Scripts\activate  # Windows
pip install -r requirements.txt
uvicorn main:app --reload --port 8000
```

### **Frontend Setup**
```bash
cd frontend
npm install
npm run dev
```

### **Access Points**
- Frontend: http://localhost:5173
- API: http://localhost:8000
- API Docs: http://localhost:8000/docs (Swagger UI)

---

## 📁 Project File Structure

```
healthbridge/
├── backend/
│   ├── main.py                 # FastAPI app entry point
│   ├── config.py               # Configuration (API keys, paths)
│   ├── database.py             # MongoDB connection
│   ├── requirements.txt        # Python dependencies
│   ├── auth/                   # Authentication
│   │   ├── router.py
│   │   └── service.py
│   ├── routes/                 # API endpoints
│   │   ├── analyze.py          # Image/symptom analysis
│   │   ├── history.py          # Report history
│   │   ├── doctor.py           # Doctor dashboard
│   │   ├── chat.py             # Messaging
│   │   └── health_profile.py   # User profiles
│   ├── services/               # Business logic
│   │   ├── groq_service.py     # AI recommendations
│   │   ├── risk_score.py       # Risk calculation
│   │   ├── cloudinary_service.py # Image storage
│   │   └── ml/                 # ML model inference
│   │       ├── ecg.py
│   │       ├── xray.py
│   │       ├── ct_scan.py
│   │       ├── skin.py
│   │       └── symptoms.py
│   └── models/
│       └── schemas.py          # Data models
│
├── frontend/
│   ├── src/
│   │   ├── App.jsx
│   │   ├── main.jsx
│   │   ├── components/         # Reusable UI components
│   │   ├── pages/              # Page components
│   │   │   ├── admin/          # Admin dashboard
│   │   │   ├── doctor/         # Doctor dashboard
│   │   │   ├── patient/        # Patient dashboard
│   │   │   └── auth/           # Login/Register
│   │   ├── services/           # API client
│   │   └── store/              # State management (Zustand)
│   ├── package.json
│   └── index.html
│
└── README.md
```

---

## 🔐 Security Features

1. **Authentication**: JWT tokens with bcrypt password hashing
2. **Authorization**: Role-based access control (RBAC)
3. **Data Privacy**: Patient data only accessible to themselves + assigned doctors
4. **Image Storage**: Encrypted storage on Cloudinary
5. **API Security**: CORS enabled, rate limiting in production

---

## 🎓 Technologies Used

| Category | Technology |
|----------|-----------|
| **Backend Framework** | FastAPI |
| **Frontend Framework** | React 18 |
| **Database** | MongoDB |
| **ML/DL** | TensorFlow, PyTorch, scikit-learn |
| **Image Processing** | OpenCV, Pillow |
| **UI Framework** | Tailwind CSS |
| **State Management** | Zustand |
| **HTTP Client** | Axios |
| **Routing** | React Router v6 |

---

## 📞 Support & Contact

For questions or issues:
- Check API documentation: http://localhost:8000/docs
- Review error logs in backend console
- Contact development team

---

**Version**: 1.0.0  
**Last Updated**: June 2026  
**Infinity AI BuildFest 2025 | Jahangirnagar University**
