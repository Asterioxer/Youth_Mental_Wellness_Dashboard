# 🌟 MindBloom Cloud Setup Guide

## Complete Cloud-Based Development & Deployment

This guide will help you set up MindBloom entirely in the cloud without any local development environment needed.

## 🚀 Phase 1: Cloud Development Environment

### Option 1: GitHub Codespaces (Recommended)
1. **Fork this repository** to your GitHub account
2. **Open in Codespaces**: Click "Code" → "Codespaces" → "Create codespace"
3. **Wait for environment setup** (automatic)
4. **Start developing** in VS Code in your browser!

### Option 2: Google Cloud Shell
1. Open [Google Cloud Console](https://console.cloud.google.com)
2. Click the **Cloud Shell** icon (terminal icon in top bar)
3. Clone your repository:
   ```bash
   git clone https://github.com/yourusername/mindbloom.git
   cd mindbloom
   ```

## 🏗️ Phase 2: Google Cloud Project Setup

### 1. Create Google Cloud Project
```bash
# Set your project ID
export PROJECT_ID="mindbloom-$(date +%s)"
gcloud projects create $PROJECT_ID --name="MindBloom"
gcloud config set project $PROJECT_ID

# Enable billing (required for most services)
# Go to: https://console.cloud.google.com/billing
```

### 2. Enable Required APIs
```bash
gcloud services enable \
  run.googleapis.com \
  cloudbuild.googleapis.com \
  containerregistry.googleapis.com \
  firestore.googleapis.com \
  firebase.googleapis.com \
  aiplatform.googleapis.com \
  storage-api.googleapis.com \
  secretmanager.googleapis.com
```

### 3. Set up Authentication
```bash
# Create service account
gcloud iam service-accounts create mindbloom-backend \
  --display-name="MindBloom Backend"

# Grant necessary roles
gcloud projects add-iam-policy-binding $PROJECT_ID \
  --member="serviceAccount:mindbloom-backend@$PROJECT_ID.iam.gserviceaccount.com" \
  --role="roles/firestore.user"

gcloud projects add-iam-policy-binding $PROJECT_ID \
  --member="serviceAccount:mindbloom-backend@$PROJECT_ID.iam.gserviceaccount.com" \
  --role="roles/storage.objectAdmin"

gcloud projects add-iam-policy-binding $PROJECT_ID \
  --member="serviceAccount:mindbloom-backend@$PROJECT_ID.iam.gserviceaccount.com" \
  --role="roles/aiplatform.user"
```

## 🔥 Phase 3: Firebase Setup

### 1. Initialize Firebase
```bash
# Install Firebase CLI
npm install -g firebase-tools

# Login to Firebase
firebase login --no-localhost

# Initialize Firebase in your project
firebase init

# Select these features:
# ✅ Firestore
# ✅ Hosting
# ✅ Functions (optional)
# ✅ Authentication
```

### 2. Configure Firebase
```bash
# Set up Firestore
firebase firestore:rules deploy

# Set up authentication providers
# Go to: https://console.firebase.google.com
# → Authentication → Sign-in method
# → Enable Email/Password and Google
```

## 🗄️ Phase 4: Database Setup

### 1. Create Firestore Database
```bash
# Create Firestore database
gcloud firestore databases create --region=us-central1

# Set up security rules (in firestore.rules)
```

### 2. Initialize Collections
```javascript
// Run this in Firebase Console
db.collection("users").doc("init").set({initialized: true});
db.collection("journal_entries").doc("init").set({initialized: true});
db.collection("mood_entries").doc("init").set({initialized: true});
db.collection("daily_checkins").doc("init").set({initialized: true});
db.collection("chat_history").doc("init").set({initialized: true});
```

## 🤖 Phase 5: AI/ML Setup

### 1. Vertex AI Initialization
```bash
# Initialize Vertex AI
gcloud ai-platform models list --region=us-central1

# Create storage bucket for models
gsutil mb gs://$PROJECT_ID-mindbloom-models
```

### 2. Model Training Setup
```bash
# Navigate to AI training directory
cd ai-training

# Install dependencies
pip install -r requirements.txt

# Run training pipeline
python vertex_ai_training.py \
  --project_id=$PROJECT_ID \
  --bucket_name=$PROJECT_ID-mindbloom-models \
  --deploy
```

## 🚢 Phase 6: Backend Deployment

### 1. Build and Deploy Backend
```bash
# Navigate to backend directory
cd backend

# Build Docker image
docker build -t gcr.io/$PROJECT_ID/mindbloom-backend .

# Push to Container Registry
docker push gcr.io/$PROJECT_ID/mindbloom-backend

# Deploy to Cloud Run
gcloud run deploy mindbloom-backend \
  --image gcr.io/$PROJECT_ID/mindbloom-backend \
  --platform managed \
  --region us-central1 \
  --allow-unauthenticated \
  --set-env-vars GOOGLE_CLOUD_PROJECT_ID=$PROJECT_ID
```

### 2. Set Environment Variables
```bash
# Get your backend URL
BACKEND_URL=$(gcloud run services describe mindbloom-backend \
  --region us-central1 --format 'value(status.url)')

echo "Backend deployed at: $BACKEND_URL"
```

## 🌐 Phase 7: Frontend Deployment

### 1. Configure Frontend
```bash
# Navigate to frontend directory
cd frontend

# Install dependencies
npm install

# Create environment file
cat > .env.production << EOF
REACT_APP_API_URL=$BACKEND_URL
REACT_APP_FIREBASE_PROJECT_ID=$PROJECT_ID
REACT_APP_FIREBASE_API_KEY=your_firebase_api_key
REACT_APP_FIREBASE_AUTH_DOMAIN=$PROJECT_ID.firebaseapp.com
EOF
```

### 2. Build and Deploy
```bash
# Build the frontend
npm run build

# Deploy to Firebase Hosting
firebase deploy --only hosting
```

## 🔄 Phase 8: CI/CD Setup

### 1. Set up Cloud Build
```bash
# Create Cloud Build trigger
gcloud builds triggers create github \
  --repo-owner=yourusername \
  --repo-name=mindbloom \
  --branch-pattern="^main$" \
  --build-config=deployment/cloudbuild.yaml
```

### 2. Configure GitHub Integration
1. Go to [Cloud Build Console](https://console.cloud.google.com/cloud-build/triggers)
2. Connect your GitHub repository
3. Set up automatic deployments

## 📊 Phase 9: Monitoring & Analytics

### 1. Set up Monitoring
```bash
# Enable monitoring
gcloud services enable monitoring.googleapis.com

# Create uptime checks
gcloud alpha monitoring uptime create-http-check mindbloom-backend \
  --hostname="your-backend-url" \
  --path="/health"
```

### 2. Set up Logging
```bash
# View logs
gcloud logs read "resource.type=cloud_run_revision"

# Set up log-based metrics
gcloud logging metrics create user_registrations \
  --description="Number of user registrations" \
  --log-filter='resource.type="cloud_run_revision" AND "user registered"'
```

## 🧪 Phase 10: Testing & Quality Assurance

### 1. Set up Automated Testing
```bash
# Run backend tests
cd backend
python -m pytest tests/

# Run frontend tests
cd frontend
npm test
```

### 2. Load Testing
```bash
# Install Artillery for load testing
npm install -g artillery

# Run load tests
artillery run load-test-config.yml
```

## 🔐 Phase 11: Security & Compliance

### 1. Set up Security
```bash
# Enable security command center
gcloud services enable securitycenter.googleapis.com

# Set up IAM policies
gcloud projects add-iam-policy-binding $PROJECT_ID \
  --member="domain:yourdomain.com" \
  --role="roles/viewer"
```

### 2. Data Privacy
- Configure Firestore security rules
- Set up data retention policies
- Implement user data export/deletion

## 🚀 Phase 12: Production Launch

### 1. Domain Setup
```bash
# Map custom domain
firebase hosting:channel:deploy production

# Set up SSL certificate (automatic with Firebase)
```

### 2. Performance Optimization
- Enable CDN
- Set up caching
- Configure auto-scaling

## 📈 Phase 13: Scaling & Optimization

### 1. Auto-scaling Configuration
```bash
# Update Cloud Run service for scaling
gcloud run services update mindbloom-backend \
  --max-instances=100 \
  --concurrency=80 \
  --cpu=2 \
  --memory=2Gi
```

### 2. Cost Optimization
- Set up budget alerts
- Use preemptible instances where possible
- Implement intelligent caching

## 🔧 Development Workflow

### Daily Development (All in Cloud)
1. **Open GitHub Codespaces** or Cloud Shell
2. **Make changes** to code
3. **Test locally** using cloud development environment
4. **Commit and push** to trigger automatic deployment
5. **Monitor** deployment in Cloud Console

### Key Commands
```bash
# View live logs
gcloud logs tail

# Deploy backend only
gcloud run deploy mindbloom-backend --source=./backend

# Deploy frontend only
firebase deploy --only hosting

# Full deployment
gcloud builds submit --config=deployment/cloudbuild.yaml
```

## 📱 Mobile Development (Optional)

### React Native Setup
```bash
# Initialize React Native project
npx react-native init MindBloomMobile

# Use same backend API
# Deploy to app stores using cloud build
```

## 🎯 Success Metrics

### Technical Metrics
- ✅ 99.9% uptime
- ✅ < 200ms API response time
- ✅ Auto-scaling working
- ✅ CI/CD pipeline functional

### Business Metrics
- ✅ User registration rate
- ✅ Daily active users
- ✅ Journal entry frequency
- ✅ AI chat engagement

## 🆘 Troubleshooting

### Common Issues
1. **Cloud Run cold starts**: Increase min instances
2. **Firestore permission errors**: Check IAM roles
3. **Firebase auth issues**: Verify domain configuration
4. **AI model errors**: Check Vertex AI quotas

### Support Resources
- [Google Cloud Support](https://cloud.google.com/support)
- [Firebase Support](https://firebase.google.com/support)
- [Community Forums](https://stackoverflow.com/questions/tagged/google-cloud-platform)

## 🎉 You're All Set!

Your MindBloom application is now running entirely in the cloud with:
- ✅ Scalable infrastructure
- ✅ AI-powered features
- ✅ Automated deployment
- ✅ Production monitoring
- ✅ Security best practices

**Total Cost**: Approximately $20-50/month for moderate usage

**Next Steps**: Start inviting users and gathering feedback for your AI-powered mental wellness platform!