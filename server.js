const express = require('express');
const cors = require('cors');
const path = require('path');

const app = express();
const PORT = process.env.PORT || 3000;

// Middleware
app.use(cors());
app.use(express.json());
app.use(express.static('.'));

// API endpoint for Gemini
app.post('/api/chat', async (req, res) => {
    const { message } = req.body;
    const API_KEY = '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';
    
    if (!message) {
        return res.status(400).json({ error: 'Message is required' });
    }
    
    try {
        console.log(`🔄 Sending message to AI: "${message}"`);
        
        // Try different models that should be available in OpenRouter
        const models = [
            'xai/grok-2-latest',
            'meta-llama/llama-3.1-70b-instruct:free',
            'google/gemini-flash-1.5:free',
            'microsoft/phi-3-mini-128k-instruct:free'
        ];
        
        for (const model of models) {
            try {
                console.log(`🔄 Trying model: ${model}`);
                
                const response = await fetch('https://openrouter.ai/api/v1/chat/completions', {
                    method: 'POST',
                    headers: {
                        'Authorization': `Bearer ${API_KEY}`,
                        'Content-Type': 'application/json',
                        'HTTP-Referer': 'http://localhost:3000',
                        'X-Title': 'AI Chatbot'
                    },
                    body: JSON.stringify({
                        model: model,
                        messages: [
                            {
                                role: 'user',
                                content: message
                            }
                        ],
                        temperature: 0.7,
                        max_tokens: 1024
                    })
                });
                
                if (response.ok) {
                    const data = await response.json();
                    
                    if (data.choices && data.choices[0] && data.choices[0].message) {
                        const responseText = data.choices[0].message.content;
                        console.log(`✅ SUCCESS with model: ${model}!`);
                        console.log(`🎯 Response: ${responseText.substring(0, 100)}...`);
                        return res.json({ response: responseText });
                    }
                } else {
                    const errorData = await response.text();
                    console.log(`❌ Model ${model} failed (${response.status}):`, errorData);
                }
            } catch (error) {
                console.log(`❌ Error with model ${model}:`, error.message);
                continue;
            }
        }
        
        throw new Error('All AI models failed. Please try again later.');
        
    } catch (error) {
        console.error('💥 Server error:', error);
        res.status(500).json({ error: `Ошибка подключения к ИИ: ${error.message}. Попробуйте еще раз.` });
    }
});

// Serve the HTML file for all other routes
app.get('*', (req, res) => {
    res.sendFile(path.join(__dirname, 'index.html'));
});

app.listen(PORT, () => {
    console.log(`Server is running on http://localhost:${PORT}`);
    console.log('Open this URL in your browser to use the chatbot');
});