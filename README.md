# AI Chatbot with Gemini AI

A modern, responsive chatbot powered by Google's Gemini AI.

## Features

- **Modern UI**: Beautiful gradient-based design with smooth animations
- **Real-time Chat**: Instant messaging with typing indicators
- **Gemini AI Integration**: Powered by Google's Gemini AI model
- **Responsive Design**: Works perfectly on desktop and mobile devices
- **Error Handling**: Robust error handling with user-friendly messages

## How to Run

### Prerequisites
- Node.js installed on your computer
- Internet connection

### Installation & Setup

1. **Install Dependencies**
   ```bash
   npm install
   ```

2. **Start the Server**
   ```bash
   npm start
   ```

3. **Open in Browser**
   Open your browser and go to: `http://localhost:3000`

### Alternative Development Mode
For development with auto-restart:
```bash
npm run dev
```

## File Structure

```
├── index.html          # Main HTML file with chat interface
├── style.css           # Modern CSS styling with gradients
├── script.js           # Frontend JavaScript with API integration
├── server.js           # Node.js backend server
├── package.json        # Project dependencies and scripts
└── README.md           # This file
```

## How to Use

1. Open `http://localhost:3000` in your browser
2. Type your message in the input field
3. Press Enter or click the Send button
4. The AI will respond with intelligent answers powered by Gemini

## Technical Details

- **Frontend**: Pure HTML, CSS, and JavaScript
- **Backend**: Node.js with Express
- **API**: Google Gemini AI (gemini-pro model)
- **CORS**: Handled by the backend server
- **Port**: 3000 (can be changed in server.js)

## API Key

The Gemini API key is included in the server.js file. For production use, consider:
1. Using environment variables for the API key
2. Implementing rate limiting
3. Adding user authentication

## Troubleshooting

### Common Issues

1. **"Cannot GET /"**
   - Make sure to run `npm install` first
   - Ensure Node.js is properly installed

2. **Port 3000 already in use**
   - Change the port in server.js or kill the process using port 3000

3. **API Errors**
   - Check your internet connection
   - Verify the API key is valid
   - Check browser console for detailed error messages

## License

This project is open source and available under the MIT License.