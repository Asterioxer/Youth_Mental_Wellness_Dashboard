# MindBloom Infrastructure as Code with Terraform

terraform {
  required_version = ">= 1.0"
  required_providers {
    google = {
      source  = "hashicorp/google"
      version = "~> 5.0"
    }
    firebase = {
      source  = "hashicorp/google"
      version = "~> 5.0"
    }
  }
}

# Variables
variable "project_id" {
  description = "Google Cloud Project ID"
  type        = string
}

variable "region" {
  description = "Default region"
  type        = string
  default     = "us-central1"
}

variable "environment" {
  description = "Environment (dev, staging, prod)"
  type        = string
  default     = "prod"
}

# Provider configuration
provider "google" {
  project = var.project_id
  region  = var.region
}

# Enable required APIs
resource "google_project_service" "required_apis" {
  for_each = toset([
    "run.googleapis.com",
    "cloudbuild.googleapis.com",
    "containerregistry.googleapis.com",
    "firestore.googleapis.com",
    "firebase.googleapis.com",
    "aiplatform.googleapis.com",
    "storage-api.googleapis.com",
    "cloudresourcemanager.googleapis.com",
    "iam.googleapis.com",
    "secretmanager.googleapis.com"
  ])

  project = var.project_id
  service = each.value

  disable_dependent_services = false
  disable_on_destroy        = false
}

# Firestore Database
resource "google_firestore_database" "mindbloom_db" {
  project     = var.project_id
  name        = "(default)"
  location_id = var.region
  type        = "FIRESTORE_NATIVE"

  depends_on = [google_project_service.required_apis]
}

# Cloud Storage bucket for file uploads
resource "google_storage_bucket" "mindbloom_storage" {
  name     = "${var.project_id}-mindbloom-storage"
  location = var.region

  uniform_bucket_level_access = true
  
  cors {
    origin          = ["*"]
    method          = ["GET", "HEAD", "PUT", "POST", "DELETE"]
    response_header = ["*"]
    max_age_seconds = 3600
  }

  lifecycle_rule {
    condition {
      age = 365
    }
    action {
      type = "Delete"
    }
  }

  depends_on = [google_project_service.required_apis]
}

# Service Account for Cloud Run
resource "google_service_account" "mindbloom_backend" {
  account_id   = "mindbloom-backend"
  display_name = "MindBloom Backend Service Account"
  project      = var.project_id
}

# IAM roles for the service account
resource "google_project_iam_member" "mindbloom_backend_roles" {
  for_each = toset([
    "roles/firestore.user",
    "roles/storage.objectAdmin",
    "roles/aiplatform.user",
    "roles/secretmanager.secretAccessor"
  ])

  project = var.project_id
  role    = each.value
  member  = "serviceAccount:${google_service_account.mindbloom_backend.email}"
}

# Secret Manager for storing sensitive configuration
resource "google_secret_manager_secret" "firebase_credentials" {
  secret_id = "firebase-credentials"
  project   = var.project_id

  replication {
    auto {}
  }

  depends_on = [google_project_service.required_apis]
}

# Cloud Run service for the backend
resource "google_cloud_run_service" "mindbloom_backend" {
  name     = "mindbloom-backend"
  location = var.region
  project  = var.project_id

  template {
    spec {
      service_account_name = google_service_account.mindbloom_backend.email
      
      containers {
        image = "gcr.io/${var.project_id}/mindbloom-backend:latest"
        
        ports {
          container_port = 8000
        }

        resources {
          limits = {
            cpu    = "2"
            memory = "2Gi"
          }
          requests = {
            cpu    = "1"
            memory = "1Gi"
          }
        }

        env {
          name  = "GOOGLE_CLOUD_PROJECT_ID"
          value = var.project_id
        }

        env {
          name  = "ENVIRONMENT"
          value = var.environment
        }
      }

      container_concurrency = 80
      timeout_seconds      = 300
    }

    metadata {
      annotations = {
        "autoscaling.knative.dev/maxScale" = "100"
        "autoscaling.knative.dev/minScale" = "0"
        "run.googleapis.com/cpu-throttling" = "true"
      }
    }
  }

  traffic {
    percent         = 100
    latest_revision = true
  }

  autogenerate_revision_name = true

  depends_on = [google_project_service.required_apis]
}

# IAM policy to allow unauthenticated access to Cloud Run
resource "google_cloud_run_service_iam_policy" "mindbloom_backend_policy" {
  location = google_cloud_run_service.mindbloom_backend.location
  project  = google_cloud_run_service.mindbloom_backend.project
  service  = google_cloud_run_service.mindbloom_backend.name

  policy_data = data.google_iam_policy.noauth.policy_data
}

data "google_iam_policy" "noauth" {
  binding {
    role = "roles/run.invoker"
    members = [
      "allUsers",
    ]
  }
}

# Vertex AI Model Registry (for future custom models)
resource "google_vertex_ai_model" "emotion_classifier" {
  count = 0  # Set to 1 when you have a trained model

  display_name = "mindbloom-emotion-classifier"
  description  = "Emotion classification model for MindBloom"
  
  # Will be configured when model is trained
  # artifact_uri = "gs://${google_storage_bucket.mindbloom_storage.name}/models/emotion-classifier"
  
  project  = var.project_id
  region   = var.region

  depends_on = [google_project_service.required_apis]
}

# Cloud Build trigger for CI/CD
resource "google_cloudbuild_trigger" "mindbloom_deploy" {
  name        = "mindbloom-deploy"
  project     = var.project_id
  description = "Deploy MindBloom on GitHub push"

  github {
    owner = "your-github-username"  # Update this
    name  = "mindbloom"             # Update this
    push {
      branch = "^main$"
    }
  }

  filename = "deployment/cloudbuild.yaml"

  substitutions = {
    _DEPLOY_REGION = var.region
  }

  depends_on = [google_project_service.required_apis]
}

# Outputs
output "backend_url" {
  description = "URL of the deployed backend service"
  value       = google_cloud_run_service.mindbloom_backend.status[0].url
}

output "project_id" {
  description = "Google Cloud Project ID"
  value       = var.project_id
}

output "storage_bucket" {
  description = "Name of the storage bucket"
  value       = google_storage_bucket.mindbloom_storage.name
}

output "firestore_database" {
  description = "Firestore database name"
  value       = google_firestore_database.mindbloom_db.name
}