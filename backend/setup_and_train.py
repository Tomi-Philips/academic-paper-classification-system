#!/usr/bin/env python3
"""
Setup and Training Script for Academic Paper Classification
This script sets up the environment and runs the complete training pipeline
"""

import subprocess
import sys
import os
from pathlib import Path

def run_command(command, cwd=None):
    """Run a command and return success status"""
    try:
        print(f"Running: {command}")
        result = subprocess.run(command, shell=True, cwd=cwd, check=True)
        return True
    except subprocess.CalledProcessError as e:
        print(f"Error running command: {command}")
        print(f"Error: {e}")
        return False

def install_requirements():
    """Install Python requirements"""
    print("Installing Python requirements...")
    
    # Check if we're in a virtual environment
    if hasattr(sys, 'real_prefix') or (hasattr(sys, 'base_prefix') and sys.base_prefix != sys.prefix):
        print("Virtual environment detected")
    else:
        print("Warning: Not in a virtual environment. Consider creating one.")
    
    # Install requirements
    if not run_command("pip install -r requirements.txt"):
        print("Failed to install requirements")
        return False
    
    print("Requirements installed successfully!")
    return True

def check_dataset():
    """Check if dataset exists"""
    dataset_path = "arXiv-DataFrame.csv"
    if not os.path.exists(dataset_path):
        print(f"Dataset not found: {dataset_path}")
        print("Please ensure the arXiv dataset is in the backend directory")
        return False
    
    print(f"Dataset found: {dataset_path}")
    return True

def run_data_preprocessing():
    """Run data preprocessing"""
    print("Running data preprocessing...")
    
    if not run_command("python data_analysis.py"):
        print("Data preprocessing failed")
        return False
    
    print("Data preprocessing completed!")
    return True

def run_model_training():
    """Run model training"""
    print("Starting model training...")
    
    # Check if CUDA is available
    try:
        import torch
        if torch.cuda.is_available():
            print(f"CUDA available: {torch.cuda.get_device_name(0)}")
            batch_size = 16
        else:
            print("CUDA not available, using CPU")
            batch_size = 8  # Smaller batch size for CPU
    except ImportError:
        print("PyTorch not installed yet")
        batch_size = 8
    
    # Run training with appropriate batch size
    training_command = f"python train_model.py --batch_size {batch_size} --num_epochs 2"
    
    if not run_command(training_command):
        print("Model training failed")
        return False
    
    print("Model training completed!")
    return True

def create_directories():
    """Create necessary directories"""
    directories = ['data', 'models', 'logs', 'uploads']
    
    for directory in directories:
        Path(directory).mkdir(exist_ok=True)
        print(f"Created directory: {directory}")

def main():
    """Main setup and training function"""
    print("🚀 Academic Paper Classification - Setup and Training")
    print("=" * 60)
    
    # Create directories
    create_directories()
    
    # Check dataset
    if not check_dataset():
        return False
    
    # Install requirements
    if not install_requirements():
        return False
    
    # Run data preprocessing
    if not run_data_preprocessing():
        return False
    
    # Ask user if they want to proceed with training
    response = input("\nData preprocessing completed. Do you want to start model training? (y/n): ")
    if response.lower() != 'y':
        print("Training skipped. You can run training later with: python train_model.py")
        return True
    
    # Run model training
    if not run_model_training():
        return False
    
    print("\n🎉 Setup and training completed successfully!")
    print("\nNext steps:")
    print("1. Test the trained model with: python test_model.py")
    print("2. Start the API server with: python main.py")
    print("3. The model is saved in: models/scibert_classifier/")
    
    return True

if __name__ == "__main__":
    success = main()
    if not success:
        sys.exit(1)
