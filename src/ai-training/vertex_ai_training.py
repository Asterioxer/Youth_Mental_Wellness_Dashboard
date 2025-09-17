"""
Vertex AI Training Pipeline for MindBloom
Emotion Classification Model Training
"""

import os
import argparse
from datetime import datetime
from google.cloud import aiplatform
from google.cloud import storage
import pandas as pd
import numpy as np
from sklearn.model_selection import train_test_split
from sklearn.metrics import classification_report, confusion_matrix
from transformers import (
    AutoTokenizer, 
    AutoModelForSequenceClassification,
    TrainingArguments,
    Trainer,
    DataCollatorWithPadding
)
from datasets import Dataset
import torch
from torch.utils.data import DataLoader
import json

class EmotionDatasetProcessor:
    """Process and prepare emotion datasets for training"""
    
    def __init__(self, project_id: str, bucket_name: str):
        self.project_id = project_id
        self.bucket_name = bucket_name
        self.storage_client = storage.Client(project=project_id)
        
        # Emotion mapping
        self.emotion_mapping = {
            0: "sadness",
            1: "joy", 
            2: "love",
            3: "anger",
            4: "fear",
            5: "surprise"
        }
        
        self.id2label = self.emotion_mapping
        self.label2id = {v: k for k, v in self.emotion_mapping.items()}
    
    def load_and_process_data(self, data_source: str = "huggingface"):
        """Load and process emotion dataset"""
        
        if data_source == "huggingface":
            # Load the emotion dataset from HuggingFace
            from datasets import load_dataset
            
            print("Loading emotion dataset from HuggingFace...")
            dataset = load_dataset("emotion")
            
            # Convert to pandas for easier manipulation
            train_df = pd.DataFrame(dataset["train"])
            val_df = pd.DataFrame(dataset["validation"])
            test_df = pd.DataFrame(dataset["test"])
            
            # Map labels to emotion names
            train_df["emotion_name"] = train_df["label"].map(self.emotion_mapping)
            val_df["emotion_name"] = val_df["label"].map(self.emotion_mapping)
            test_df["emotion_name"] = test_df["label"].map(self.emotion_mapping)
            
            return train_df, val_df, test_df
        
        elif data_source == "custom":
            # Load custom MindBloom dataset (if available)
            # This would be user journal entries with emotion labels
            return self._load_custom_mindbloom_data()
    
    def _load_custom_mindbloom_data(self):
        """Load custom MindBloom user data for training"""
        # This would load anonymized user journal entries
        # with emotion labels for training
        
        # For now, return empty - implement when you have data
        print("Custom MindBloom data loading not implemented yet")
        return None, None, None
    
    def augment_data_for_mental_health(self, train_df: pd.DataFrame):
        """Augment dataset with mental health specific examples"""
        
        # Add mental health specific examples
        mental_health_examples = [
            {"text": "I feel overwhelmed with everything going on", "label": 0, "emotion_name": "sadness"},
            {"text": "Had a really good therapy session today", "label": 1, "emotion_name": "joy"},
            {"text": "Grateful for my support system", "label": 2, "emotion_name": "love"},
            {"text": "I'm so frustrated with my anxiety", "label": 3, "emotion_name": "anger"},
            {"text": "Worried about my mental health lately", "label": 4, "emotion_name": "fear"},
            {"text": "Actually felt happy today for the first time in weeks", "label": 5, "emotion_name": "surprise"},
            {"text": "Meditation helped me feel more centered", "label": 1, "emotion_name": "joy"},
            {"text": "I love how journaling helps me process emotions", "label": 2, "emotion_name": "love"},
            {"text": "Panic attack hit me out of nowhere", "label": 4, "emotion_name": "fear"},
            {"text": "Finally found a therapist that understands me", "label": 1, "emotion_name": "joy"},
        ]
        
        augmented_df = pd.DataFrame(mental_health_examples)
        
        # Combine with original data
        combined_df = pd.concat([train_df, augmented_df], ignore_index=True)
        
        return combined_df

class VertexAIModelTrainer:
    """Train emotion classification model on Vertex AI"""
    
    def __init__(self, project_id: str, region: str = "us-central1"):
        self.project_id = project_id
        self.region = region
        
        # Initialize Vertex AI
        aiplatform.init(project=project_id, location=region)
        
        # Model configuration
        self.model_name = "distilbert-base-uncased"
        self.num_labels = 6
        self.max_length = 128
        
    def prepare_datasets(self, train_df: pd.DataFrame, val_df: pd.DataFrame):
        """Prepare datasets for training"""
        
        # Initialize tokenizer
        tokenizer = AutoTokenizer.from_pretrained(self.model_name)
        
        def tokenize_function(examples):
            return tokenizer(
                examples["text"],
                truncation=True,
                padding=True,
                max_length=self.max_length
            )
        
        # Convert to HuggingFace datasets
        train_dataset = Dataset.from_pandas(train_df[["text", "label"]])
        val_dataset = Dataset.from_pandas(val_df[["text", "label"]])
        
        # Tokenize
        train_dataset = train_dataset.map(tokenize_function, batched=True)
        val_dataset = val_dataset.map(tokenize_function, batched=True)
        
        return train_dataset, val_dataset, tokenizer
    
    def create_model(self, num_labels: int):
        """Create the model for training"""
        
        model = AutoModelForSequenceClassification.from_pretrained(
            self.model_name,
            num_labels=num_labels,
            id2label={i: label for i, label in enumerate(["sadness", "joy", "love", "anger", "fear", "surprise"])},
            label2id={label: i for i, label in enumerate(["sadness", "joy", "love", "anger", "fear", "surprise"])}
        )
        
        return model
    
    def train_model(self, train_dataset, val_dataset, tokenizer):
        """Train the emotion classification model"""
        
        print("Starting model training...")
        
        # Create model
        model = self.create_model(self.num_labels)
        
        # Training arguments
        training_args = TrainingArguments(
            output_dir=f"./results/mindbloom-emotion-{datetime.now().strftime('%Y%m%d_%H%M%S')}",
            num_train_epochs=3,
            per_device_train_batch_size=16,
            per_device_eval_batch_size=16,
            warmup_steps=500,
            weight_decay=0.01,
            logging_dir="./logs",
            logging_steps=10,
            evaluation_strategy="epoch",
            save_strategy="epoch",
            load_best_model_at_end=True,
            metric_for_best_model="eval_loss",
            greater_is_better=False,
            learning_rate=2e-5,
            fp16=True,  # Use mixed precision if available
        )
        
        # Data collator
        data_collator = DataCollatorWithPadding(tokenizer=tokenizer)
        
        # Trainer
        trainer = Trainer(
            model=model,
            args=training_args,
            train_dataset=train_dataset,
            eval_dataset=val_dataset,
            tokenizer=tokenizer,
            data_collator=data_collator,
            compute_metrics=self.compute_metrics,
        )
        
        # Train the model
        trainer.train()
        
        # Save the model
        model_save_path = f"./mindbloom_emotion_model_{datetime.now().strftime('%Y%m%d_%H%M%S')}"
        trainer.save_model(model_save_path)
        tokenizer.save_pretrained(model_save_path)
        
        print(f"Model saved to: {model_save_path}")
        
        return trainer, model_save_path
    
    def compute_metrics(self, eval_pred):
        """Compute metrics for evaluation"""
        
        predictions, labels = eval_pred
        predictions = np.argmax(predictions, axis=1)
        
        from sklearn.metrics import accuracy_score, precision_recall_fscore_support
        
        accuracy = accuracy_score(labels, predictions)
        precision, recall, f1, _ = precision_recall_fscore_support(labels, predictions, average='weighted')
        
        return {
            'accuracy': accuracy,
            'f1': f1,
            'precision': precision,
            'recall': recall
        }
    
    def deploy_to_vertex_ai(self, model_path: str):
        """Deploy trained model to Vertex AI"""
        
        print("Deploying model to Vertex AI...")
        
        # Upload model to Vertex AI Model Registry
        model = aiplatform.Model.upload(
            display_name="mindbloom-emotion-classifier",
            artifact_uri=model_path,
            serving_container_image_uri="gcr.io/cloud-aiplatform/prediction/pytorch-cpu.1-9:latest",
            description="Emotion classification model for MindBloom mental wellness app"
        )
        
        # Create endpoint
        endpoint = aiplatform.Endpoint.create(
            display_name="mindbloom-emotion-endpoint"
        )
        
        # Deploy model to endpoint
        model.deploy(
            endpoint=endpoint,
            machine_type="n1-standard-2",
            min_replica_count=1,
            max_replica_count=5,
            accelerator_type=None,  # Use CPU for cost efficiency
        )
        
        print(f"Model deployed to endpoint: {endpoint.resource_name}")
        
        return endpoint

class ModelEvaluator:
    """Evaluate model performance on mental health specific metrics"""
    
    def __init__(self):
        self.emotion_mapping = {
            0: "sadness", 1: "joy", 2: "love", 
            3: "anger", 4: "fear", 5: "surprise"
        }
    
    def evaluate_model(self, model, tokenizer, test_dataset):
        """Comprehensive model evaluation"""
        
        print("Evaluating model performance...")
        
        # Prepare test data
        test_texts = test_dataset["text"]
        test_labels = test_dataset["label"]
        
        # Make predictions
        predictions = []
        model.eval()
        
        with torch.no_grad():
            for text in test_texts:
                inputs = tokenizer(
                    text, 
                    return_tensors="pt", 
                    truncation=True, 
                    padding=True, 
                    max_length=128
                )
                
                outputs = model(**inputs)
                pred = torch.argmax(outputs.logits, dim=-1).item()
                predictions.append(pred)
        
        # Calculate metrics
        from sklearn.metrics import classification_report, confusion_matrix
        
        print("\n=== Classification Report ===")
        report = classification_report(
            test_labels, 
            predictions, 
            target_names=list(self.emotion_mapping.values()),
            digits=4
        )
        print(report)
        
        print("\n=== Confusion Matrix ===")
        cm = confusion_matrix(test_labels, predictions)
        print(cm)
        
        # Mental health specific evaluation
        self._evaluate_mental_health_performance(test_labels, predictions)
        
        return {
            "classification_report": report,
            "confusion_matrix": cm.tolist(),
            "predictions": predictions
        }
    
    def _evaluate_mental_health_performance(self, true_labels, predictions):
        """Evaluate performance on mental health specific metrics"""
        
        # Focus on negative emotions (important for mental health)
        negative_emotions = [0, 3, 4]  # sadness, anger, fear
        positive_emotions = [1, 2, 5]  # joy, love, surprise
        
        # Calculate sensitivity to negative emotions
        negative_recall = []
        for emotion in negative_emotions:
            true_positives = sum(1 for t, p in zip(true_labels, predictions) 
                               if t == emotion and p == emotion)
            actual_positives = sum(1 for t in true_labels if t == emotion)
            
            if actual_positives > 0:
                recall = true_positives / actual_positives
                negative_recall.append(recall)
                print(f"Recall for {self.emotion_mapping[emotion]}: {recall:.3f}")
        
        avg_negative_recall = sum(negative_recall) / len(negative_recall) if negative_recall else 0
        print(f"Average recall for negative emotions: {avg_negative_recall:.3f}")

def main():
    """Main training pipeline"""
    
    parser = argparse.ArgumentParser(description="Train MindBloom emotion classification model")
    parser.add_argument("--project_id", required=True, help="Google Cloud Project ID")
    parser.add_argument("--bucket_name", required=True, help="Cloud Storage bucket name")
    parser.add_argument("--region", default="us-central1", help="Training region")
    parser.add_argument("--deploy", action="store_true", help="Deploy model to Vertex AI")
    
    args = parser.parse_args()
    
    # Initialize components
    data_processor = EmotionDatasetProcessor(args.project_id, args.bucket_name)
    trainer = VertexAIModelTrainer(args.project_id, args.region)
    evaluator = ModelEvaluator()
    
    # Load and process data
    print("Loading and processing data...")
    train_df, val_df, test_df = data_processor.load_and_process_data()
    
    if train_df is None:
        print("Failed to load data. Exiting.")
        return
    
    # Augment with mental health specific examples
    train_df = data_processor.augment_data_for_mental_health(train_df)
    
    print(f"Training samples: {len(train_df)}")
    print(f"Validation samples: {len(val_df)}")
    print(f"Test samples: {len(test_df)}")
    
    # Prepare datasets
    train_dataset, val_dataset, tokenizer = trainer.prepare_datasets(train_df, val_df)
    
    # Train model
    trained_model, model_path = trainer.train_model(train_dataset, val_dataset, tokenizer)
    
    # Evaluate model
    model = trained_model.model
    evaluation_results = evaluator.evaluate_model(model, tokenizer, test_df)
    
    # Save evaluation results
    with open(f"{model_path}/evaluation_results.json", "w") as f:
        json.dump(evaluation_results, f, indent=2)
    
    # Deploy to Vertex AI if requested
    if args.deploy:
        endpoint = trainer.deploy_to_vertex_ai(model_path)
        print(f"Model deployed successfully to: {endpoint.resource_name}")
    
    print("Training pipeline completed successfully!")

if __name__ == "__main__":
    main()