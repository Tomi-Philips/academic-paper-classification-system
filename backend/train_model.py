#!/usr/bin/env python3
"""
Model Training Script for Academic Paper Classification
Trains a SciBERT model for discipline classification
"""

import os
import json
import pandas as pd
import numpy as np
import torch
from torch.utils.data import Dataset, DataLoader
from transformers import (
    AutoTokenizer, 
    AutoModelForSequenceClassification,
    TrainingArguments, 
    Trainer,
    EarlyStoppingCallback
)
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import LabelEncoder
from sklearn.metrics import accuracy_score, classification_report, confusion_matrix
import pickle
from datetime import datetime
import argparse

class PaperDataset(Dataset):
    """Dataset class for academic papers"""
    
    def __init__(self, texts, labels, tokenizer, max_length=512):
        self.texts = texts
        self.labels = labels
        self.tokenizer = tokenizer
        self.max_length = max_length
    
    def __len__(self):
        return len(self.texts)
    
    def __getitem__(self, idx):
        text = str(self.texts[idx])
        label = self.labels[idx]
        
        # Tokenize text
        encoding = self.tokenizer(
            text,
            truncation=True,
            padding='max_length',
            max_length=self.max_length,
            return_tensors='pt'
        )
        
        return {
            'input_ids': encoding['input_ids'].flatten(),
            'attention_mask': encoding['attention_mask'].flatten(),
            'labels': torch.tensor(label, dtype=torch.long)
        }

def load_data(data_path='data/training_data.csv', label_mapping_path='data/label_mapping.json'):
    """Load preprocessed training data"""
    print("Loading training data...")
    
    # Load training data
    df = pd.read_csv(data_path)
    
    # Load label mapping
    with open(label_mapping_path, 'r') as f:
        label_mapping = json.load(f)
    
    # Create reverse mapping
    id_to_label = {v: k for k, v in label_mapping.items()}
    
    # Encode labels
    label_encoder = LabelEncoder()
    label_encoder.fit(list(label_mapping.keys()))
    
    texts = df['Text'].tolist()
    labels = label_encoder.transform(df['Discipline'])
    
    print(f"Loaded {len(texts)} samples")
    print(f"Number of classes: {len(label_mapping)}")
    print(f"Classes: {list(label_mapping.keys())}")
    
    return texts, labels, label_encoder, label_mapping

def create_data_splits(texts, labels, test_size=0.2, val_size=0.1, random_state=42):
    """Create train/validation/test splits"""
    print("Creating data splits...")
    
    # First split: train+val vs test
    X_temp, X_test, y_temp, y_test = train_test_split(
        texts, labels, test_size=test_size, random_state=random_state, stratify=labels
    )
    
    # Second split: train vs val
    val_size_adjusted = val_size / (1 - test_size)
    X_train, X_val, y_train, y_val = train_test_split(
        X_temp, y_temp, test_size=val_size_adjusted, random_state=random_state, stratify=y_temp
    )
    
    print(f"Train samples: {len(X_train)}")
    print(f"Validation samples: {len(X_val)}")
    print(f"Test samples: {len(X_test)}")
    
    return X_train, X_val, X_test, y_train, y_val, y_test

def compute_metrics(eval_pred):
    """Compute metrics for evaluation"""
    predictions, labels = eval_pred
    predictions = np.argmax(predictions, axis=1)
    
    accuracy = accuracy_score(labels, predictions)
    
    return {
        'accuracy': accuracy,
    }

def train_model(
    X_train, y_train, X_val, y_val, 
    label_encoder, 
    model_name='allenai/scibert_scivocab_uncased',
    output_dir='models/scibert_classifier',
    max_length=512,
    batch_size=16,
    num_epochs=3,
    learning_rate=2e-5,
    warmup_steps=500,
    weight_decay=0.01
):
    """Train the SciBERT model"""
    print("Initializing model training...")
    
    # Load tokenizer and model
    tokenizer = AutoTokenizer.from_pretrained(model_name)
    model = AutoModelForSequenceClassification.from_pretrained(
        model_name,
        num_labels=len(label_encoder.classes_)
    )
    
    # Create datasets
    train_dataset = PaperDataset(X_train, y_train, tokenizer, max_length)
    val_dataset = PaperDataset(X_val, y_val, tokenizer, max_length)
    
    # Training arguments
    training_args = TrainingArguments(
        output_dir=output_dir,
        num_train_epochs=num_epochs,
        per_device_train_batch_size=batch_size,
        per_device_eval_batch_size=batch_size,
        warmup_steps=warmup_steps,
        weight_decay=weight_decay,
        learning_rate=learning_rate,
        logging_dir=f'{output_dir}/logs',
        logging_steps=100,
        evaluation_strategy="steps",
        eval_steps=500,
        save_strategy="steps",
        save_steps=500,
        load_best_model_at_end=True,
        metric_for_best_model="accuracy",
        greater_is_better=True,
        save_total_limit=2,
        report_to=None,  # Disable wandb logging
    )
    
    # Initialize trainer
    trainer = Trainer(
        model=model,
        args=training_args,
        train_dataset=train_dataset,
        eval_dataset=val_dataset,
        compute_metrics=compute_metrics,
        callbacks=[EarlyStoppingCallback(early_stopping_patience=3)]
    )
    
    # Train model
    print("Starting training...")
    trainer.train()
    
    # Save model and tokenizer
    print(f"Saving model to {output_dir}")
    trainer.save_model()
    tokenizer.save_pretrained(output_dir)
    
    # Save label encoder
    with open(os.path.join(output_dir, 'label_encoder.pkl'), 'wb') as f:
        pickle.dump(label_encoder, f)
    
    return trainer, model, tokenizer

def evaluate_model(trainer, X_test, y_test, label_encoder, tokenizer, max_length=512):
    """Evaluate the trained model"""
    print("Evaluating model on test set...")
    
    # Create test dataset
    test_dataset = PaperDataset(X_test, y_test, tokenizer, max_length)
    
    # Evaluate
    eval_results = trainer.evaluate(test_dataset)
    
    # Get predictions
    predictions = trainer.predict(test_dataset)
    y_pred = np.argmax(predictions.predictions, axis=1)
    
    # Calculate detailed metrics
    accuracy = accuracy_score(y_test, y_pred)
    report = classification_report(
        y_test, y_pred, 
        target_names=label_encoder.classes_,
        output_dict=True
    )
    
    print(f"Test Accuracy: {accuracy:.4f}")
    print("\nClassification Report:")
    print(classification_report(y_test, y_pred, target_names=label_encoder.classes_))
    
    # Save evaluation results
    eval_results_detailed = {
        'test_accuracy': accuracy,
        'classification_report': report,
        'eval_results': eval_results,
        'timestamp': datetime.now().isoformat()
    }
    
    with open(os.path.join(trainer.args.output_dir, 'evaluation_results.json'), 'w') as f:
        json.dump(eval_results_detailed, f, indent=2)
    
    return eval_results_detailed

def main():
    """Main training function"""
    parser = argparse.ArgumentParser(description='Train SciBERT for paper classification')
    parser.add_argument('--data_path', default='data/training_data.csv', help='Path to training data')
    parser.add_argument('--label_mapping_path', default='data/label_mapping.json', help='Path to label mapping')
    parser.add_argument('--output_dir', default='models/scibert_classifier', help='Output directory for model')
    parser.add_argument('--batch_size', type=int, default=16, help='Batch size')
    parser.add_argument('--num_epochs', type=int, default=3, help='Number of epochs')
    parser.add_argument('--learning_rate', type=float, default=2e-5, help='Learning rate')
    parser.add_argument('--max_length', type=int, default=512, help='Maximum sequence length')
    
    args = parser.parse_args()
    
    # Create output directory
    os.makedirs(args.output_dir, exist_ok=True)
    
    # Load data
    texts, labels, label_encoder, label_mapping = load_data(args.data_path, args.label_mapping_path)
    
    # Create data splits
    X_train, X_val, X_test, y_train, y_val, y_test = create_data_splits(texts, labels)
    
    # Train model
    trainer, model, tokenizer = train_model(
        X_train, y_train, X_val, y_val,
        label_encoder,
        output_dir=args.output_dir,
        max_length=args.max_length,
        batch_size=args.batch_size,
        num_epochs=args.num_epochs,
        learning_rate=args.learning_rate
    )
    
    # Evaluate model
    eval_results = evaluate_model(trainer, X_test, y_test, label_encoder, tokenizer, args.max_length)
    
    print("\nTraining completed successfully!")
    print(f"Model saved to: {args.output_dir}")
    print(f"Test accuracy: {eval_results['test_accuracy']:.4f}")

if __name__ == "__main__":
    main()
