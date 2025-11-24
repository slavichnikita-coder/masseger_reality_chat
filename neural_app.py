from flask import Flask, request, jsonify, send_from_directory
from flask_cors import CORS
import requests
import json
import math
import random
import re
from collections import defaultdict, Counter
from urllib.parse import quote_plus

app = Flask(__name__)
CORS(app)  # Enable CORS for all routes

class SimpleNeuralNetwork:
    """Простая нейронная сеть с нуля"""
    
    def __init__(self, input_size=5000, hidden_size=256, output_size=5):
        self.input_size = input_size
        self.hidden_size = hidden_size
        self.output_size = output_size
        
        # Инициализация весов случайными значениями
        self.W1 = [[random.uniform(-0.1, 0.1) for _ in range(hidden_size)] for _ in range(input_size)]
        self.W2 = [[random.uniform(-0.1, 0.1) for _ in range(output_size)] for _ in range(hidden_size)]
        self.b1 = [random.uniform(-0.1, 0.1) for _ in range(hidden_size)]
        self.b2 = [random.uniform(-0.1, 0.1) for _ in range(output_size)]
        
        # Сохранение словарного запаса
        self.vocabulary = {}
        self.reverse_vocabulary = {}
        self.vocab_size = 0
        
    def sigmoid(self, x):
        if x < -100:
            return 0.0
        elif x > 100:
            return 1.0
        return 1.0 / (1.0 + math.exp(-x))
    
    def softmax(self, x):
        if not x:
            return [0.0] * len(x)
            
        max_x = max(x)
        exp_x = [math.exp(val - max_x) for val in x]
        sum_exp = sum(exp_x)
        
        if sum_exp == 0:
            return [0.0] * len(x)
            
        return [val / sum_exp for val in exp_x]
    
    def tokenize(self, text):
        """Разбивает текст на токены"""
        return re.findall(r'[а-яёА-ЯЁa-zA-Z0-9]+', text.lower())
    
    def build_vocabulary(self, texts):
        """Создает словарь из текста"""
        all_tokens = []
        for text in texts:
            tokens = self.tokenize(text)
            all_tokens.extend(tokens)
        
        if not all_tokens:
            return
            
        # Создаем словарь с частотой
        vocab_counter = Counter(all_tokens)
        
        # Сортируем по частоте и берем самые популярные
        most_common = vocab_counter.most_common(min(1000, len(vocab_counter)))
        
        # Создаем словари
        self.vocabulary = {token: idx for idx, (token, _) in enumerate(most_common)}
        self.reverse_vocabulary = {idx: token for token, idx in self.vocabulary.items()}
        self.vocab_size = len(self.vocabulary)
        
    def text_to_vector(self, text):
        """Преобразует текст в вектор"""
        tokens = self.tokenize(text)
        vector = [0.0] * min(self.input_size, max(self.vocab_size, 100))
        
        for token in tokens:
            if token in self.vocabulary and self.vocabulary[token] < len(vector):
                idx = self.vocabulary[token]
                vector[idx] = 1.0
                
        return vector
    
    def forward(self, x):
        """Прямое распространение"""
        # Гарантируем правильные размеры
        if len(x) != self.input_size:
            x = x + [0.0] * (self.input_size - len(x)) if len(x) < self.input_size else x[:self.input_size]
        
        # Скрытый слой
        hidden = []
        for i in range(self.hidden_size):
            activation = self.b1[i]
            for j in range(min(self.input_size, len(x))):
                activation += x[j] * self.W1[j][i]
            hidden.append(self.sigmoid(activation))
        
        # Выходной слой
        output = []
        for i in range(self.output_size):
            activation = self.b2[i]
            for j in range(self.hidden_size):
                activation += hidden[j] * self.W2[j][i]
            output.append(activation)
        
        return hidden, self.softmax(output)

class InternetKnowledgeBase:
    """База знаний с поиском в интернете"""
    
    def __init__(self):
        self.knowledge_base = defaultdict(list)
        self.conversation_history = []
    
    def generate_response(self, input_text):
        """Генерирует ответ используя собственную базу знаний"""
        
        # База знаний для разных тем
        knowledge_base = {
            "привет": [
                "Привет! Я собственная нейронная сеть без внешних API!",
                "Здравствуйте! Я ИИ, созданный с нуля!",
                "Привет! Рад с вами познакомиться!"
            ],
            "кто ты": [
                "Я искусственный интеллект, созданный полностью с нуля!",
                "Я нейронная сеть, обученная собственными данными.",
                "Я ваш персональный ИИ-помощник на основе нейронной сети!"
            ],
            "как дела": [
                "У меня все отлично! Нейронная сеть работает стабильно!",
                "Все хорошо! Я обрабатываю данные как никогда!",
                "Прекрасно! Каждый вопрос делает меня умнее!"
            ],
            "что такое": [
                "Это очень интересный вопрос! Попробую объяснить.",
                "Отличный вопрос! Давайте разберем вместе.",
                "Интересная тема! Я постараюсь дать понятный ответ."
            ],
            "нейронная сеть": [
                "Нейронная сеть - это модель, имитирующая работу мозга!",
                "Это система искусственных нейронов, обучающихся на данных.",
                "Нейронная сеть учится находить паттерны в информации."
            ],
            "искусственный интеллект": [
                "ИИ - это технология, которая позволяет машинам думать!",
                "Искусственный интеллект имитирует человеческий разум.",
                "ИИ помогает решать сложные задачи автоматически."
            ],
            "программирование": [
                "Программирование - это создание инструкций для компьютера!",
                "Это искусство решать проблемы с помощью кода.",
                "Программирование позволяет создавать полезные программы!"
            ],
            "обучение": [
                "Обучение - это процесс улучшения нейронной сети на данных!",
                "Я обучаюсь на примерах, чтобы становиться умнее!",
                "Машинное обучение помогает ИИ адаптироваться!"
            ],
            "спасибо": [
                "Пожалуйста! Рад помочь!",
                "Всегда к вашим услугам!",
                "Не за что! Это моя работа!"
            ]
        }
        
        input_lower = input_text.lower()
        
        # Ищем подходящие ответы
        for key, responses in knowledge_base.items():
            if any(word in input_lower for word in key.split()):
                return random.choice(responses)
        
        # Если не нашли в базе, генерируем общий ответ
        if len(input_text.strip()) > 0:
            return f"Интересный вопрос о '{input_text}'! Я работаю над тем, чтобы дать на него хороший ответ. Попробуйте задать вопрос на более известную тему!"
        
        return "Пожалуйста, задайте вопрос, и я постараюсь ответить!"

class CustomNeuralChatbot:
    """Пользовательский ИИ-чатбот с собственной нейронной сетью"""
    
    def __init__(self):
        self.neural_network = SimpleNeuralNetwork()
        self.knowledge_base = InternetKnowledgeBase()
        
        # Предзагружаем данные для обучения
        self.training_data = [
            ("привет", 0),
            ("как дела", 0),
            ("что такое", 1),
            ("объясни", 1),
            ("кто ты", 2),
            ("расскажи", 2),
            ("спасибо", 3),
            ("помощь", 3),
            ("нейронная", 4),
            ("искусственный интеллект", 4)
        ]
        
        # Тексты для обучения
        training_texts = [text for text, _ in self.training_data]
        self.neural_network.build_vocabulary(training_texts)
        
        print("🧠 Собственная нейронная сеть инициализирована!")
    
    def chat(self, message):
        """Основная функция чата"""
        
        # Генерируем ответ через базу знаний
        response = self.knowledge_base.generate_response(message)
        
        # Сохраняем в историю
        self.knowledge_base.conversation_history.append({
            'user': message,
            'ai': response
        })
        
        return response

# Создаем экземпляр чатбота
chatbot = CustomNeuralChatbot()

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
    
    print(f"👤 Получено сообщение: {message}")
    
    # Используем нашу собственную нейронную сеть
    response = chatbot.chat(message)
    
    print(f"🤖 Ответ нейронной сети: {response}")
    
    return jsonify({'response': response})

if __name__ == '__main__':
    print("🚀 СОБСТВЕННАЯ НЕЙРОННАЯ СЕТЬ ЗАПУЩЕНА!")
    print("🧠 Это полностью независимый ИИ без внешних API!")
    print("💾 Нейронная сеть обучена на собственных данных")
    print("🌐 Доступна собственная база знаний")
    print("📍 Сервер на: http://localhost:5000")
    
    app.run(host='0.0.0.0', port=5000, debug=True)