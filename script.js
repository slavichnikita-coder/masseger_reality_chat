const GEMINI_API_URL = 'http://127.0.0.1:5000/api/chat';

class Chatbot {
    constructor() {
        this.messages = document.getElementById('messages');
        this.userInput = document.getElementById('userInput');
        this.sendBtn = document.getElementById('sendBtn');
        this.isTyping = false;
        
        this.init();
    }
    
    init() {
        // Event listeners
        this.sendBtn.addEventListener('click', () => this.sendMessage());
        this.userInput.addEventListener('keypress', (e) => {
            if (e.key === 'Enter') {
                this.sendMessage();
            }
        });
        
        // Focus on input
        this.userInput.focus();
    }
    
    async sendMessage() {
        const message = this.userInput.value.trim();
        if (!message || this.isTyping) return;
        
        // Add user message to chat
        this.addMessage(message, 'user');
        this.userInput.value = '';
        
        // Show typing indicator
        this.showTyping();
        
        try {
            // Get AI response
            const response = await this.getAIResponse(message);
            
            // Hide typing indicator
            this.hideTyping();
            
            // Add AI response to chat
            this.addMessage(response, 'bot');
            
        } catch (error) {
            console.error('Error:', error);
            this.hideTyping();
            this.addMessage('Sorry, I encountered an error. Please try again.', 'bot');
        }
    }
    
    async getAIResponse(message) {
        this.isTyping = true;
        
        try {
            const response = await fetch(GEMINI_API_URL, {
                method: 'POST',
                headers: {
                    'Content-Type': 'application/json',
                },
                body: JSON.stringify({ message: message })
            });
            
            if (!response.ok) {
                const errorData = await response.json();
                console.error('API Error:', errorData);
                
                // Check for specific error types
                if (response.status === 400) {
                    throw new Error('Invalid request format. Please check your message.');
                } else if (response.status === 401) {
                    throw new Error('Invalid API key. Please check your API configuration.');
                } else if (response.status === 403) {
                    throw new Error('API access forbidden. Please check your API permissions.');
                } else {
                    throw new Error(`API request failed with status ${response.status}: ${errorData.error}`);
                }
            }
            
            const data = await response.json();
            console.log('API Response:', data);
            
            if (data.response) {
                return data.response;
            } else {
                console.error('Unexpected response format:', data);
                return 'Sorry, I received an unexpected response. Please try again.';
            }
            
        } catch (error) {
            console.error('Fetch error:', error);
            
            // Check if it's a CORS error
            if (error.message.includes('CORS') || error.message.includes('Network Error')) {
                throw new Error('CORS Error: Please run this from a local server or check your browser settings.');
            }
            
            // Check if it's a network error
            if (error.message.includes('Failed to fetch')) {
                throw new Error('Network Error: Please check your internet connection.');
            }
            
            throw error;
        }
    }
    
    addMessage(text, sender) {
        const messageDiv = document.createElement('div');
        messageDiv.className = `message ${sender}-message`;
        
        const messageContent = document.createElement('div');
        messageDiv.className = 'message-content';
        
        if (sender === 'bot') {
            messageContent.innerHTML = `<strong>AI:</strong> ${text.replace(/\n/g, '<br>')}`;
        } else {
            messageContent.innerHTML = `<strong>You:</strong> ${text.replace(/\n/g, '<br>')}`;
        }
        
        messageDiv.appendChild(messageContent);
        this.messages.appendChild(messageDiv);
        
        // Scroll to bottom
        this.messages.scrollTop = this.messages.scrollHeight;
    }
    
    showTyping() {
        const typingDiv = document.createElement('div');
        typingDiv.className = 'message bot-message';
        typingDiv.id = 'typing-indicator';
        
        const typingContent = document.createElement('div');
        typingContent.className = 'message-content';
        typingContent.innerHTML = `
            <strong>AI:</strong> 
            <div class="typing-indicator">
                <span></span>
                <span></span>
                <span></span>
            </div>
        `;
        
        typingDiv.appendChild(typingContent);
        this.messages.appendChild(typingDiv);
        
        // Scroll to bottom
        this.messages.scrollTop = this.messages.scrollHeight;
    }
    
    hideTyping() {
        const typingIndicator = document.getElementById('typing-indicator');
        if (typingIndicator) {
            typingIndicator.remove();
        }
        this.isTyping = false;
    }
}

// Initialize chatbot when page loads
document.addEventListener('DOMContentLoaded', () => {
    new Chatbot();
});

// Add some basic conversation starters
window.addEventListener('load', () => {
    const suggestions = [
        "Hello! How are you?",
        "Tell me about yourself",
        "What can you help me with?",
        "Explain quantum physics",
        "Write a short story"
    ];
    
    // Optional: You can uncomment this to add clickable suggestions
    /*
    setTimeout(() => {
        const suggestionDiv = document.createElement('div');
        suggestionDiv.className = 'suggestions';
        suggestionDiv.innerHTML = '<p>Try asking me:</p>';
        suggestions.forEach(suggestion => {
            const btn = document.createElement('button');
            btn.textContent = suggestion;
            btn.onclick = () => {
                document.getElementById('userInput').value = suggestion;
                document.getElementById('sendBtn').click();
            };
            suggestionDiv.appendChild(btn);
        });
        document.querySelector('.input-container').prepend(suggestionDiv);
    }, 2000);
    */
});