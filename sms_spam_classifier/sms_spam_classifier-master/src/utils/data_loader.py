import os
import pandas as pd
from urllib.request import urlopen
import zipfile
import io

# URL to the UCI SMS Spam Collection dataset
DATASET_URL = "https://archive.ics.uci.edu/ml/machine-learning-databases/00228/smsspamcollection.zip"
DATA_DIR = "data"
DATASET_PATH = os.path.join(DATA_DIR, "spam.csv")

def download_dataset():
    """Download and extract the SMS Spam Collection dataset"""
    # Create data directory if it doesn't exist
    os.makedirs(DATA_DIR, exist_ok=True)
    
    # Download the zip file
    with urlopen(DATASET_URL) as zipresp:
        with zipfile.ZipFile(io.BytesIO(zipresp.read())) as zfile:
            zfile.extractall(DATA_DIR)
    
    # Rename and process the extracted file
    sms_file = os.path.join(DATA_DIR, "SMSSpamCollection")
    
    # Read the file and convert to DataFrame
    with open(sms_file, 'r', encoding='utf-8') as f:
        lines = f.readlines()
    
    # Create DataFrame
    messages = []
    labels = []
    
    for line in lines:
        parts = line.strip().split('\t')
        if len(parts) >= 2:
            label = parts[0].lower()
            message = parts[1]
            
            labels.append(label)
            messages.append(message)
    
    df = pd.DataFrame({
        'label': labels,
        'message': messages
    })
    
    # Save as CSV
    df.to_csv(DATASET_PATH, index=False)
    
    return df

def load_dataset():
    """Load the SMS dataset from disk or download if not available"""
    if not os.path.exists(DATASET_PATH):
        return download_dataset()
    
    return pd.read_csv(DATASET_PATH)