import { useState, useEffect } from 'react';

const DATASET_URL = "https://archive.ics.uci.edu/ml/machine-learning-databases/00228/smsspamcollection.zip";

export interface SMSMessage {
  label: 'spam' | 'ham';
  message: string;
}

export async function fetchDataset(): Promise<SMSMessage[]> {
  const response = await fetch(DATASET_URL);
  const blob = await response.blob();
  
  // Use JSZip to extract the content
  const JSZip = (await import('jszip')).default;
  const zip = await JSZip.loadAsync(blob);
  
  // Get the SMSSpamCollection file from the zip
  const content = await zip.file('SMSSpamCollection')?.async('string');
  if (!content) throw new Error('Could not find SMSSpamCollection in zip');
  
  // Parse the content
  return content.split('\n')
    .filter(line => line.trim())
    .map(line => {
      const [label, ...messageParts] = line.split('\t');
      return {
        label: label.toLowerCase() as 'spam' | 'ham',
        message: messageParts.join('\t').trim()
      };
    });
}

export function useDataset() {
  const [data, setData] = useState<SMSMessage[]>([]);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState<string | null>(null);

  useEffect(() => {
    fetchDataset()
      .then(setData)
      .catch(err => setError(err.message))
      .finally(() => setLoading(false));
  }, []);

  return { data, loading, error };
}