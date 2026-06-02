# 🤖 Multilingual WhatsApp Health Chatbot

A sophisticated WhatsApp chatbot built with Flask and Twilio that provides health consultations and business information in multiple languages (English, Hindi, Tamil, and Odia).

## 🌟 Features

- **Multi-language Support**: Automatic language detection and responses in English, Hindi, Tamil, and Odia
- **Health Consultations**: Comprehensive medical guidance for various conditions
- **Business Information**: Company hours, products, and pricing information
- **Fuzzy Matching**: Intelligent message understanding using fuzzy string matching
- **WhatsApp Integration**: Direct integration with WhatsApp via Twilio

## 🛠️ Technologies Used

- **Python 3.x**
- **Flask** - Web framework
- **Twilio** - WhatsApp integration
- **FuzzyWuzzy** - String matching
- **python-Levenshtein** - Enhanced performance for fuzzy matching
- **ngrok** - Tunnel for local development

## 📋 Prerequisites

```bash
pip install flask
pip install twilio
pip install fuzzywuzzy
pip install python-Levenshtein
pip install python-dotenv
```

## 🚀 Setup and Installation

1. **Clone the repository**
   ```bash
   git clone <repository-url>
   cd WhatsApp-chatbot
   ```

2. **Create virtual environment**
   ```bash
   python -m venv venv
   venv\Scripts\activate  # Windows
   # source venv/bin/activate  # Linux/Mac
   ```

3. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

4. **Set up environment variables**
   Create a `.env` file with your Twilio credentials:
   ```
   TWILIO_ACCOUNT_SID=your_account_sid
   TWILIO_AUTH_TOKEN=your_auth_token
   ```

5. **Run the application**
   ```bash
   python app.py
   ```

6. **Expose using ngrok**
   ```bash
   ngrok http 5000
   ```

7. **Configure Twilio webhook**
   Set your webhook URL in Twilio console to:
   ```
   https://your-ngrok-url.ngrok-free.dev/webhook
   ```

## 🎯 Supported Intents and Responses

### 🌐 Multi-Language Support

The chatbot automatically detects the language based on Unicode characters and responds accordingly.

#### Supported Languages:
- **English** (Default)
- **Hindi** (हिंदी)
- **Tamil** (தமிழ்)
- **Odia** (ଓଡିଆ)

---

## 📝 Intent Categories

### 1. 👋 General Conversation

#### **Greeting Intent**
**Keywords/Phrases:**
- **English**: hello, hi, hey, howdy, greetings
- **Hindi**: नमस्ते, हैलो, हाय, प्रणाम
- **Tamil**: வணக்கம், ஹலோ, வாங்க
- **Odia**: ନମସ୍କାର, ହେଲୋ, କେମିତି ଅଛ

**Sample Responses:**
- **English**: "Hello! How can I assist you today?"
- **Hindi**: "नमस्ते! आज मैं आपकी कैसे सहायता कर सकता हूं?"
- **Tamil**: "வணக்கம்! இன்று நான் உங்களுக்கு எப்படி உதவ முடியும்?"
- **Odia**: "ନମସ୍କାର! ଆଜି ମୁଁ ଆପଣଙ୍କୁ କିପରି ସାହାଯ୍ୟ କରିପାରିବି?"

#### **Farewell Intent**
**Keywords/Phrases:**
- **English**: bye, goodbye, see you, later
- **Hindi**: अलविदा, बाय, मिलते हैं
- **Tamil**: பிரியாவிடை, போய் வாங்க
- **Odia**: ବିଦାୟ, ଯାଅ

**Sample Responses:**
- **English**: "Goodbye! Feel free to message again if you need anything."
- **Hindi**: "अलविदा! यदि आपको कुछ और चाहिए तो फिर से संदेश भेजें।"
- **Tamil**: "பிரியாவிடை! ஏதாவது தேவைப்பட்டால் மீண்டும் செய்தி அனுப்புங்கள்।"
- **Odia**: "ବିଦାୟ! ଯଦି କିଛି ଦରକାର ହୁଏ ତେବେ ପୁଣି ମେସେଜ କରନ୍ତୁ।"

#### **Thanks Intent**
**Keywords/Phrases:**
- **English**: thank, thanks, appreciate, grateful
- **Hindi**: धन्यवाद, शुक्रिया, थैंक्स
- **Tamil**: நன்றி, தாங்க்யூ
- **Odia**: ଧନ୍ୟବାଦ, ଥାଙ୍କ ୟୁ

**Sample Responses:**
- **English**: "You're welcome! Is there anything else I can help with?"
- **Hindi**: "आपका स्वागत है! क्या कुछ और मदद चाहिए?"
- **Tamil**: "உங்களை வரவேற்கிறேன்! வேறு ஏதாவது உதவி தேவையா?"
- **Odia**: "ଆପଣଙ୍କୁ ସ୍ୱାଗତ! ଆଉ କିଛି ସାହାଯ୍ୟ ଦରକାର?"

---

### 2. 🏢 Business Information

#### **Business Hours Intent**
**Keywords/Phrases:**
- **English**: hour, open, close, time, schedule

**Sample Responses:**
- **English**: "Our business hours are Monday-Friday, 9am-5pm."

#### **Products Intent**
**Keywords/Phrases:**
- **English**: product, offer, sell, item

**Sample Responses:**
- **English**: "We offer a range of digital solutions including website development, mobile apps, and AI integration."

#### **Pricing Intent**
**Keywords/Phrases:**
- **English**: price, cost, how much, pricing

**Sample Responses:**
- **English**: "Our pricing varies based on project requirements. Would you like to speak with a sales representative?"

---

### 3. 🏥 Health Consultation Intents

#### **Pregnancy & Vaccines Intent**
**Keywords/Phrases:**
- **English**: pregnant, pregnancy, vaccine, vaccination, tetanus, flu shot
- **Hindi**: गर्भावस्था, टीका, प्रेग्नेंट
- **Tamil**: கர்ப்பம், தடுப்பூசி
- **Odia**: ଗର୍ଭାବସ୍ଥା, ଟିକା

**Sample Responses:**
- **English**: "Some vaccines like tetanus and influenza are safe during pregnancy. Always consult your gynecologist before taking any vaccine during pregnancy."
- **Hindi**: "गर्भावस्था के दौरान कुछ टीके जैसे टेटनस और फ्लू सुरक्षित हैं। गर्भावस्था के दौरान कोई भी टीका या दवा लेने से पहले हमेशा अपने स्त्री रोग विशेषज्ञ से सलाह लें।"
- **Tamil**: "கர்ப்ப காலத்தில் சில தடுப்பூசிகள் பாதுகாப்பானவை। கர்ப்ப காலத்தில் எந்த தடுப்பூசி அல்லது மருந்து எடுப்பதற்கு முன்பும் உங்கள் மகளிர் நல மருத்துவரை அணுகவும்।"
- **Odia**: "ଗର୍ଭାବସ୍ଥାରେ କିଛି ଟିକା ସୁରକ୍ଷିତ। ଗର୍ଭାବସ୍ଥାରେ କୌଣସି ଟିକା ନେବା ପୂର୍ବରୁ ସର୍ବଦା ଆପଣଙ୍କ ସ୍ତ୍ରୀରୋଗ ବିଶେଷଜ୍ଞଙ୍କ ସହ ପରାମର୍ଶ କରନ୍ତୁ।"

#### **Stress Management Intent**
**Keywords/Phrases:**
- **English**: stress, stressed, anxiety, pressure, overwhelmed
- **Hindi**: तनाव, चिंता, परेशानी, दबाव
- **Tamil**: மன அழுத்தம், கவலை, டென்ஷன்
- **Odia**: ମାନସିକ ଚାପ, ଚିନ୍ତା, ଟେନସନ

**Sample Responses:**
- **English**: "Stress can be managed through breathing exercises, meditation, regular physical activity, and proper sleep. Start with 10 minutes daily of deep breathing or meditation."
- **Hindi**: "तनाव को सांस की तकनीकों, ध्यान, नियमित व्यायाम और उचित नींद से नियंत्रित किया जा सकता है। रोजाना 10 मिनट गहरी सांस लेने का अभ्यास करें।"
- **Tamil**: "மன அழுத்தத்தை சுவாச பயிற்சிகள், தியானம், வழக்கமான உடல் செயல்பாடு மற்றும் முறையான தூக்கம் மூலம் நிர்வகிக்க முடியும்।"
- **Odia**: "ମାନସିକ ଚାପକୁ ସ୍ୱାସ ପ୍ରସ୍ୱାସ, ଧ୍ୟାନ, ନିୟମିତ ବ୍ୟାୟାମ ଏବଂ ଉଚିତ ନିଦ୍ରା ଦ୍ୱାରା ନିୟନ୍ତ୍ରଣ କରାଯାଇପାରେ।"

#### **Bipolar Disorder Intent**
**Keywords/Phrases:**
- **English**: mood swing, mood change, bipolar, energy, manic, depression
- **Hindi**: मूड, मानसिक, डिप्रेशन, उदासी
- **Tamil**: மனநிலை, மூட், டிப்ரெஷன்
- **Odia**: ମନୋଭାବ, ଡିପ୍ରେସନ

**Sample Responses:**
- **English**: "Mood swings and sleep disturbances may indicate a mental health issue. Stress management, therapy, and consulting a psychiatrist is recommended."
- **Hindi**: "मूड में बदलाव और नींद की समस्या मानसिक स्वास्थ्य की समस्या का संकेत हो सकती है। तनाव प्रबंधन, थेरेपी और मनोचिकित्सक से सलाह लेना उचित होगा।"
- **Tamil**: "மனநிலை மாற்றங்கள் மற்றும் தூக்கக் குறைபாடு மனநல பிரச்சனைகளைக் குறிக்கலாம். மன அழுத்த மேலாண்மை, மனநல ஆலோசனை மற்றும் சைகியாட்ரிஸ்ட் பார்வை பரிந்துரைக்கப்படுகிறது।"
- **Odia**: "ମନୋଭାବ ପରିବର୍ତ୍ତନ ଏବଂ ନିଦ୍ରା ବିକଳ୍ପ ମାନସିକ ସ୍ୱାସ୍ଥ୍ୟ ସମସ୍ୟାର ସୂଚନା ହୋଇପାରେ। ଚାପ ପରିଚାଳନା, ଥେରାପି ଏବଂ ସାଇକିଆଟ୍ରିସ୍ଟ ସହ ପରାମର୍ଶ ସୁପାରିସ୍।"

#### **Chickenpox Intent**
**Keywords/Phrases:**
- **English**: spots, rash, blisters, chickenpox, varicella, fever spots
- **Hindi**: चेचक, दाने, ففোले, बुखार
- **Tamil**: சிக்கன்பாக்ஸ், புள்ளிகள், காய்ச்சல்
- **Odia**: ଚିକେନପକ୍ସ, ଦାଗ, ଜ୍ୱର

**Sample Responses:**
- **English**: "These sound like common chickenpox symptoms. Keep the child isolated, avoid scratching, maintain hydration. Consult a pediatrician if fever rises or blisters worsen."
- **Hindi**: "यह आमतौर पर चिकनपॉक्स के लक्षण हो सकते हैं। बच्चे को अलग रखें, खुजली से बचाएं। यदि बुखार बढ़े या ففোले बिगड़ें तो बाल रोग विशेषज्ञ से परामर्श लें।"
- **Tamil**: "இது சிக்கன்பாக்ஸ் பொதுவான அறிகுறிகள் இருக்கலாம். குழந்தையை தனித்து வைத்திருங்கள். காய்ச்சல் அதிகரித்தால் குழந்தை மருத்துவ நிபுணரை அணுகுங்கள்।"
- **Odia**: "ଏହା ସାଧାରଣ ଚିକେନ୍ପକ୍ସ ଲକ୍ଷଣ ହୋଇପାରେ। ଶିଶୁକୁ ବିଭକ୍ତ କରନ୍ତୁ। ଜ୍ୱର ବଢ଼ିଲେ ପେଡିଆଟ୍ରିସିଆନ୍ ସହ ପରାମର୍ଶ।"

#### **COVID-19 Intent**
**Keywords/Phrases:**
- **English**: covid, coronavirus, cough, fever, weak, fatigue, tired
- **Hindi**: कोरोना, खांसी, बुखार, कमजोरी
- **Tamil**: கோவிட், காசி, காய்ச்சல், சோர்வு
- **Odia**: କୋଭିଡ, କାଶି, ଜ୍ୱର, କ୍ଷୀଣତା

**Sample Responses:**
- **English**: "These could be mild COVID-19 symptoms. Isolate, monitor temperature and oxygen levels. Consult a doctor for testing. Seek emergency care if breathing difficulty develops."
- **Hindi**: "यह हल्के COVID-19 के लक्षण लग रहे हैं। अलग रहें, तापमान और ऑक्सीजन मॉनिटर करें। परीक्षण के लिए डॉक्टर से सलाह लें।"
- **Tamil**: "இது மிதமான COVID-19 அறிகுறிகள் போல் இருக்கலாம். தனித்து இருக்கவும். சோதனைக்காக மருத்துவரை அணுகவும்।"
- **Odia**: "ଏହା ସାଧାରଣ COVID-19 ଲକ୍ଷଣ ହୋଇପାରେ। ବିଭକ୍ତ ରହନ୍ତୁ। ପରୀକ୍ଷା ପାଇଁ ଡାକ୍ତରଙ୍କୁ ଦେଖନ୍ତୁ।"

#### **Insomnia Intent**
**Keywords/Phrases:**
- **English**: sleep, insomnia, cant sleep, sleepless, awake, tired
- **Hindi**: नींद, अनिद्रा, सो नहीं पा रहा
- **Tamil**: தூக்கம், தூங்க முடியவில்லை
- **Odia**: ନିଦ୍ରା, ଶୋଇପାରୁ ନାହିଁ

**Sample Responses:**
- **English**: "Sleep problems can be challenging. Improve sleep hygiene: avoid screens before bed, maintain a fixed sleep schedule, practice relaxation exercises. Consult a doctor if it continues for weeks."
- **Hindi**: "नींद की समस्या के लिए: सोने से पहले फोन और स्क्रीन से दूरी बनाएं, नियमित नींद का समय तय करें। अगर समस्या हफ्तों तक जारी रहे तो डॉक्टर से परामर्श लें।"
- **Tamil**: "தூக்கத்தை மேம்படுத்த: தூங்குவதற்கு முன் ஃபோன் பயன்படுத்தாதீர்கள். வாரங்களாக தொடர்ந்தால் மருத்துவரை அணுகவும்।"
- **Odia**: "ନିଦ୍ରାର ସ୍ୱାସ୍ଥ୍ୟ ସୁଧାରଣା ପାଇଁ: ରାତିରେ ଫୋନ୍ ବ୍ୟବହାର ବନ୍ଦ କରନ୍ତୁ। ସପ୍ତାହ ଧରି ଚାଲିଲେ ଡାକ୍ତରଙ୍କୁ ଦେଖନ୍ତୁ।"

#### **Malaria Intent**
**Keywords/Phrases:**
- **English**: malaria, high fever, chills, headache, mosquito, nausea
- **Hindi**: मलेरिया, बुखार, ठंड, सिरदर्द
- **Tamil**: மலேரியா, காய்ச்சல், குளிர்ச்சி
- **Odia**: ମ୍ୟାଲେରିଆ, ଜ୍ୱର, ଥଣ୍ଡା

**Sample Responses:**
- **English**: "Mosquito-borne disease like malaria or dengue is possible. Get a blood test urgently, rest, drink fluids, and consult a doctor immediately."
- **Hindi**: "मच्छर से फैलने वाली बीमারी (मलेरिया/डेंगू) की संभावना है। तुरंत रक्त जांच कराएं। आराम करें, पानी पिएं और डॉक्टर से परामर्श लें।"
- **Tamil**: "இது ஈரப்பத மத்தியில் பரவக்கூடிய நோய் (மலேரியா/டெங்கு) வாய்ப்பு இருக்கலாம். உடனடி ரத்த பரிசோதனை செய்யவும்।"
- **Odia**: "ଏହା ମାଛର ଦ୍ୱାରା ସଂକ୍ରମିତ ରୋଗ (ମ୍ୟାଲେରିଆ/ଡେଙ୍ଗୁ) ହେବା ସମ୍ଭାବନା ଅଛି। ତତ୍କାଳ ରକ୍ତ ପରୀକ୍ଷା କରାନ୍ତୁ।"

#### **Pulmonary Hypertension Intent**
**Keywords/Phrases:**
- **English**: shortness of breath, breathing difficulty, chest pain, dizziness

**Sample Responses:**
- **English**: "Symptoms may indicate a serious pulmonary or heart condition. Consult a cardiologist or pulmonologist immediately. Follow lifestyle modifications and medication guidance as advised by your doctor."

#### **Yellow Fever Intent**
**Keywords/Phrases:**
- **English**: yellow fever, jaundice, yellow eyes, muscle pain, travel fever

**Sample Responses:**
- **English**: "Immediate medical care is necessary. Possible yellow fever symptoms require urgent attention. Stay hydrated, use mosquito protection, and consult a doctor urgently."

#### **Zika Virus Intent**
**Keywords/Phrases:**
- **English**: zika, joint pain, red eyes, pregnant, mosquito bite

**Sample Responses:**
- **English**: "Zika virus is possible. Consult a doctor immediately, especially if pregnant. Rest, stay hydrated, and use mosquito protection."

---

## 🔧 Technical Implementation

### Language Detection Algorithm
The chatbot uses Unicode character detection to identify the language:
- **Hindi**: Devanagari script (अ-ह range)
- **Tamil**: Tamil script (அ-ன range)  
- **Odia**: Odia script (ଅ-ହ range)
- **English**: Default fallback

### Fuzzy Matching
- Uses FuzzyWuzzy library for intelligent text matching
- 70% threshold for intent recognition
- Handles typos and variations in user input

### Response Selection
- Random selection from predefined response arrays
- Language-specific responses based on detected language
- Fallback messages in appropriate languages

## 📱 Usage Examples

### English Conversation:
```
User: "Hello"
Bot: "Hello! How can I assist you today?"

User: "I have stress"
Bot: "Stress can be managed through breathing exercises, meditation, regular physical activity, and proper sleep."
```

### Hindi Conversation:
```
User: "नमस्ते"  
Bot: "नमस्ते! आज मैं आपकी कैसे सहायता कर सकता हूं?"

User: "मुझे तनाव है"
Bot: "तनाव को सांस की तकनीकों, ध्यान, नियमित व्यायाम से नियंत्रित किया जा सकता है।"
```

### Tamil Conversation:
```
User: "வணக்கம்"
Bot: "வணக்கம்! இன்று நான் உங்களுக்கு எப்படி உதவ முடியும்?"

User: "எனக்கு மன அழுத்தம்"
Bot: "மன அழுத்தத்தை சுவாச பயிற்சிகள், தியானம் மூலம் நிர்வகிக்க முடியும்।"
```

## ⚠️ Important Medical Disclaimer

**This chatbot provides general health information only and should not replace professional medical advice. Always consult with qualified healthcare professionals for medical concerns.**

## 🤝 Contributing

1. Fork the repository
2. Create your feature branch (`git checkout -b feature/AmazingFeature`)
3. Commit your changes (`git commit -m 'Add some AmazingFeature'`)
4. Push to the branch (`git push origin feature/AmazingFeature`)
5. Open a Pull Request

## 📄 License

This project is licensed under the MIT License - see the LICENSE file for details.

## 👨‍💻 Developer

Created for SIH (Smart India Hackathon) 2025

---

## 📞 Support

For support and queries, please contact the development team or create an issue in the repository.