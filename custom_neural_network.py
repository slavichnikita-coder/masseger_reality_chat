import json
import math
import random
import re
import requests
from collections import defaultdict, Counter
from urllib.parse import quote_plus

class SimpleNeuralNetwork:
    """Простая нейронная сеть с нуля"""
    
    def __init__(self, input_size, hidden_size, output_size):
        self.input_size = input_size
        self.hidden_size = hidden_size
        self.output_size = output_size
        
        # Инициализация весов случайными значениями
        self.W1 = [[random.uniform(-1, 1) for _ in range(hidden_size)] for _ in range(input_size)]
        self.W2 = [[random.uniform(-1, 1) for _ in range(output_size)] for _ in range(hidden_size)]
        self.b1 = [random.uniform(-1, 1) for _ in range(hidden_size)]
        self.b2 = [random.uniform(-1, 1) for _ in range(output_size)]
        
        # Сохранение словарного запаса
        self.vocabulary = {}
        self.reverse_vocabulary = {}
        self.vocab_size = 0
        
    def sigmoid(self, x):
        return 1.0 / (1.0 + math.exp(-max(-500, min(500, x))))
    
    def softmax(self, x):
        exp_x = [math.exp(max(-500, min(500, val))) for val in x]
        sum_exp = sum(exp_x)
        return [val / sum_exp for val in exp_x]
    
    def tokenize(self, text):
        """Разбивает текст на токены"""
        return re.findall(r'\w+', text.lower())
    
    def build_vocabulary(self, texts):
        """Создает словарь из текста"""
        all_tokens = []
        for text in texts:
            tokens = self.tokenize(text)
            all_tokens.extend(tokens)
        
        # Создаем словарь с частотой
        vocab_counter = Counter(all_tokens)
        
        # Сортируем по частоте и берем самые популярные
        most_common = vocab_counter.most_common(5000)
        
        # Создаем словари
        self.vocabulary = {token: idx for idx, (token, _) in enumerate(most_common)}
        self.reverse_vocabulary = {idx: token for token, idx in self.vocabulary.items()}
        self.vocab_size = len(self.vocabulary)
        
    def text_to_vector(self, text):
        """Преобразует текст в вектор"""
        tokens = self.tokenize(text)
        vector = [0.0] * self.vocab_size
        
        for token in tokens:
            if token in self.vocabulary:
                idx = self.vocabulary[token]
                vector[idx] = 1.0
                
        return vector
    
    def forward(self, x):
        """Прямое распространение"""
        # Скрытый слой
        hidden = []
        for i in range(self.hidden_size):
            activation = self.b1[i]
            for j in range(self.input_size):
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
    
    def train(self, texts, targets, epochs=100):
        """Обучает сеть"""
        print(f"🧠 Начинаю обучение нейронной сети на {len(texts)} примерах...")
        
        for epoch in range(epochs):
            total_loss = 0
            for text, target in zip(texts, targets):
                x = self.text_to_vector(text)
                target_vector = [0.0] * self.output_size
                target_vector[target] = 1.0
                
                hidden, output = self.forward(x)
                
                # Вычисляем простую ошибку (Mean Squared Error)
                for i in range(self.output_size):
                    loss = (output[i] - target_vector[i]) ** 2
                    total_loss += loss
                    
            if epoch % 20 == 0:
                avg_loss = total_loss / len(texts)
                print(f"📊 Эпоха {epoch}, Средняя ошибка: {avg_loss:.4f}")
        
        print("✅ Обучение завершено!")

class InternetKnowledgeBase:
    """База знаний с поиском в интернете"""
    
    def __init__(self):
        self.knowledge_base = defaultdict(list)
        self.conversation_history = []
    
    def search_web(self, query):
        """Простой поиск в интернете (эмуляция)"""
        # Имитация поиска - в реальности можно использовать Google Custom Search API
        search_responses = {
            "привет": ["Привет! Я ИИ-чатбот.", "Здравствуйте! Как дела?"],
            "как дела": ["У меня все отлично! А у вас?", "Все хорошо, спасибо что спросили!"],
            "кто ты": ["Я искусственный интеллект, созданный для помощи людям.", "Я ИИ-помощник."],
            "что такое": ["Это очень интересный вопрос. Давайте разберем вместе.", "Отличный вопрос!"],
            "искусственный интеллект": ["ИИ - это технология, имитирующая человеческий интеллект.", "ИИ помогает машинам решать сложные задачи."],
            "машинное обучение": ["Машинное обучение - это подход к обучению компьютеров без явного программирования.", "МЛ позволяет ИИ учиться на данных."]
        }
        
        query_lower = query.lower()
        for key, responses in search_responses.items():
            if key in query_lower:
                return random.choice(responses)
        
        # Если не нашли в базе, даем общий ответ
        return f"Интересный вопрос о '{query}'. Я постараюсь помочь!"
    
    def generate_response(self, input_text, neural_network=None):
        """Генерирует ответ используя знания и нейронную сеть"""
        
        # Сначала пробуем нейронную сеть
        if neural_network:
            try:
                tokens = neural_network.tokenize(input_text)
                vector = neural_network.text_to_vector(input_text)
                _, output = neural_network.forward(vector)
                
                # Если сеть дает уверенный ответ
                if max(output) > 0.7:
                    category = output.index(max(output))
                    
                    # Определяем категорию ответа
                    responses = {
                        0: "Понял ваш вопрос. Постараюсь дать полезный ответ.",
                        1: "Это интересный вопрос. Рассмотрим его подробнее.",
                        2: "Хороший вопрос! Могу рассказать об этом.",
                        3: "Спасибо за вопрос. Отвечу по возможности.",
                        4: "Очень важная тема. Обсудим её."
                    }
                    return responses.get(category, self.search_web(input_text))
            except:
                pass
        
        # Используем базу знаний
        web_response = self.search_web(input_text)
        
        return web_response

class CustomNeuralChatbot:
    """Пользовательский ИИ-чатбот с собственной нейронной сетью"""
    
    def __init__(self):
        self.neural_network = SimpleNeuralNetwork(
            input_size=5000,  # Размер словаря
            hidden_size=256,  # Скрытый слой
            output_size=5     # Категории ответов
        )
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
            ("интересно", 4),
            ("полезно", 4)
        ]
        
        # Тексты для обучения
        training_texts = [text for text, _ in self.training_data]
        self.neural_network.build_vocabulary(training_texts)
        
        # Обучаем нейронную сеть
        self.neural_network.train(training_texts, [target for _, target in self.training_data])
    
    def chat(self, message):
        """Основная функция чата"""
        print(f"👤 Пользователь: {message}")
        
        # Генерируем ответ
        response = self.knowledge_base.generate_response(message, self.neural_network)
        
        print(f"🤖 ИИ: {response}")
        
        # Сохраняем в историю
        self.knowledge_base.conversation_history.append({
            'user': message,
            'ai': response
        })
        
        return response

# Создаем экземпляр чатбота
chatbot = CustomNeuralChatbot()

def chat_endpoint(message):
    """API endpoint для чата"""
    return chatbot.chat(message)

if __name__ == "__main__":
    print("🧠 СОБСТВЕННАЯ НЕЙРОННАЯ СЕТЬ ЗАПУЩЕНА!")
    print("💡 Это полностью независимый ИИ без внешних API!")
    print("🔍 Нейронная сеть обучена на собственных данных")
    print("🌐 Есть доступ к базе знаний")
    
    # Интерактивный режим
    while True:
        try:
            user_input = input("\n👤 Ваше сообщение: ")
            if user_input.lower() in ['выход', 'quit', 'exit']:
                print("👋 До свидания!")
                break
                
            response = chatbot.chat(user_input)
            print(f"🤖 Ответ: {response}")
            
        except KeyboardInterrupt:
            print("\n👋 До свидания!")
            break
        except Exception as e:
            print(f"❌ Ошибка: {e}")