import React, { useState, useCallback } from 'react';
import { MessageSquare, Shield, ShieldAlert, Info } from 'lucide-react';
import * as tf from '@tensorflow/tfjs';

function App() {
  const [message, setMessage] = useState('');
  const [result, setResult] = useState<{ isSpam: boolean; probability: number } | null>(null);
  const [isLoading, setIsLoading] = useState(false);

  const analyzeMessage = useCallback(async () => {
    setIsLoading(true);
    // Simulated ML prediction (replace with actual TensorFlow.js model)
    await new Promise(resolve => setTimeout(resolve, 1000));
    const probability = Math.random();
    setResult({
      isSpam: probability > 0.5,
      probability
    });
    setIsLoading(false);
  }, [message]);

  return (
    <div className="min-h-screen bg-gradient-to-br from-blue-50 to-purple-50 p-6">
      <div className="max-w-4xl mx-auto">
        {/* Header */}
        <div className="text-center mb-12">
          <h1 className="text-4xl font-bold bg-clip-text text-transparent bg-gradient-to-r from-blue-600 to-purple-600 mb-4">
            SMS Spam Detector
          </h1>
          <p className="text-gray-600">Detect unwanted spam messages using AI</p>
        </div>

        {/* Main Content */}
        <div className="grid grid-cols-1 md:grid-cols-3 gap-6">
          {/* Input Section */}
          <div className="md:col-span-2">
            <div className="backdrop-blur-lg bg-white/70 rounded-2xl p-6 shadow-xl border border-white/20">
              <div className="flex items-center gap-2 mb-4">
                <MessageSquare className="text-blue-600" />
                <h2 className="text-xl font-semibold">Check your message</h2>
              </div>
              <textarea
                value={message}
                onChange={(e) => setMessage(e.target.value)}
                className="w-full h-32 p-4 rounded-xl bg-white/50 border border-gray-200 focus:ring-2 focus:ring-blue-500 focus:border-transparent transition-all"
                placeholder="Type or paste your SMS message here..."
              />
              <button
                onClick={analyzeMessage}
                disabled={!message || isLoading}
                className={`mt-4 w-full py-3 px-6 rounded-xl font-medium transition-all ${
                  !message || isLoading
                    ? 'bg-gray-200 text-gray-500 cursor-not-allowed'
                    : 'bg-blue-600 text-white hover:bg-blue-700 hover:shadow-lg'
                }`}
              >
                {isLoading ? 'Analyzing...' : 'Analyze Message'}
              </button>
            </div>

            {/* Results Section */}
            {result && (
              <div className="backdrop-blur-lg bg-white/70 rounded-2xl p-6 shadow-xl border border-white/20 mt-6">
                <div className="flex items-center gap-2 mb-4">
                  {result.isSpam ? (
                    <ShieldAlert className="text-red-500" />
                  ) : (
                    <Shield className="text-green-500" />
                  )}
                  <h2 className="text-xl font-semibold">Analysis Result</h2>
                </div>
                <div className={`p-4 rounded-xl ${
                  result.isSpam ? 'bg-red-50' : 'bg-green-50'
                }`}>
                  <p className={`text-lg font-medium ${
                    result.isSpam ? 'text-red-700' : 'text-green-700'
                  }`}>
                    {result.isSpam ? 'Spam Detected' : 'Message is Safe'}
                  </p>
                  <div className="mt-2">
                    <div className="h-2 w-full bg-gray-200 rounded-full overflow-hidden">
                      <div
                        className={`h-full transition-all duration-500 ${
                          result.isSpam ? 'bg-red-500' : 'bg-green-500'
                        }`}
                        style={{ width: `${result.probability * 100}%` }}
                      />
                    </div>
                    <p className="text-sm text-gray-600 mt-1">
                      Spam Probability: {(result.probability * 100).toFixed(1)}%
                    </p>
                  </div>
                </div>
              </div>
            )}
          </div>

          {/* Info Panel */}
          <div className="backdrop-blur-lg bg-white/70 rounded-2xl p-6 shadow-xl border border-white/20 h-fit">
            <div className="flex items-center gap-2 mb-4">
              <Info className="text-blue-600" />
              <h2 className="text-xl font-semibold">About</h2>
            </div>
            <div className="space-y-4">
              <p className="text-gray-600">
                This SMS spam detector uses machine learning to identify unwanted messages.
                It analyzes patterns and characteristics commonly found in spam messages.
              </p>
              <div className="border-t border-gray-200 pt-4">
                <h3 className="font-medium text-gray-800 mb-2">Common Spam Indicators:</h3>
                <ul className="list-disc list-inside text-gray-600 space-y-1">
                  <li>Urgent or time-sensitive claims</li>
                  <li>Requests for personal information</li>
                  <li>Promises of money or prizes</li>
                  <li>Unusual sender numbers</li>
                </ul>
              </div>
            </div>
          </div>
        </div>
      </div>
    </div>
  );
}

export default App;