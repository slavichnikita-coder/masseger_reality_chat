from flask import Flask, request, jsonify, send_from_directory
from flask_cors import CORS
import requests
import os

app = Flask(__name__)
CORS(app)  # Enable CORS for all routes

# API Key from OpenRouter
API_KEY = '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'

@app.route('/')
def index():
    return send_from_directory('.', 'index.html')

@app.route('/<path:filename>')
def serve_static(filename):
    return send_from_directory('.', filename)

@app.route('/api/chat', methods=['POST'])
def chat():
    data = request.get_json()
    message = data.get('message')
    
    if not message:
        return jsonify({'error': 'Message is required'}), 400
    
    print(f"🔄 Sending message to AI: {message}")
    
    # Try different models that should be available in OpenRouter
    models = [
        'meta-llama/llama-3.2-1b-instruct:free',
        'google/gemma-2-9b-it:free',
        'mistralai/mistral-7b-instruct:free',
        'microsoft/phi-3.5-mini-instruct:free',
        'meta-llama/llama-3.1-8b-instruct:free',
        'qwen/qwen-2.5-7b-instruct:free'
    ]
    
    for model in models:
        try:
            print(f"🔄 Trying model: {model}")
            
            # Create a proper system prompt for better responses
            system_prompt = "You are a helpful AI assistant. Answer in Russian when asked in Russian. Be concise and helpful. Do not use markdown tags like [INST] or [OUT]."
            
            response = requests.post(
                'https://openrouter.ai/api/v1/chat/completions',
                headers={
                    'Authorization': f'Bearer {API_KEY}',
                    'Content-Type': 'application/json',
                    'HTTP-Referer': 'http://localhost:5000',
                    'X-Title': 'AI Chatbot'
                },
                json={
                    'model': model,
                    'messages': [
                        {
                            'role': 'system',
                            'content': system_prompt
                        },
                        {
                            'role': 'user',
                            'content': message
                        }
                    ],
                    'temperature': 0.7,
                    'max_tokens': 1024
                }
            )
            
            if response.status_code == 200:
                data = response.json()
                
                if 'choices' in data and len(data['choices']) > 0:
                    response_text = data['choices'][0]['message']['content']
                    
                    # Clean up the response text
                    response_text = clean_ai_response(response_text)
                    
                    if response_text and len(response_text.strip()) > 0:
                        print(f"✅ SUCCESS with model: {model}!")
                        print(f"🎯 Response: {response_text[:100]}...")
                        return jsonify({'response': response_text})
            else:
                error_data = response.text
                print(f"❌ Model {model} failed ({response.status_code}): {error_data}")
                
        except Exception as error:
            print(f"❌ Error with model {model}: {error}")
            continue
    
    # If no models worked, return fallback message
    return jsonify({'response': 'Извините, все ИИ-модели сейчас недоступны. Попробуйте позже.'})

def clean_ai_response(text):
    """Clean up AI response text"""
    import re
    
    # Remove instruction tags and system messages
    text = re.sub(r'\[INST\](.*?)\[/INST\]', r'\1', text, flags=re.DOTALL)
    text = re.sub(r'\[OUT\](.*?)\[/OUT\]', r'\1', text, flags=re.DOTALL)
    text = re.sub(r'\[/?(INST|OUT)\]', '', text)
    
    # Remove system instructions
    text = re.sub(r'(You are|You should|Instructions:|System:).*?\n', '', text, flags=re.IGNORECASE | re.DOTALL)
    
    # Clean up whitespace
    text = re.sub(r'\n\s*\n', '\n', text)
    text = text.strip()
    
    # Ensure we have a meaningful response
    if not text or len(text.strip()) < 3:
        return None
        
    return text

if __name__ == '__main__':
    print("🚀 Starting Python AI Chatbot...")
    print("📍 Server running on: http://localhost:5000")
    print("🤖 Open this URL in your browser to use the chatbot!")
    app.run(host='0.0.0.0', port=5000, debug=True)