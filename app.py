# app.py 
import os 
from flask import Flask, request, Response 
from twilio.twiml.messaging_response import MessagingResponse 
from dotenv import load_dotenv 
from fuzzywuzzy import fuzz 
import random 
 
# Load environment variables 
load_dotenv() 

# Install with: pip install fuzzywuzzy 
def detect_language(message):
    """Detect the language of the input message"""
    # Hindi indicators
    hindi_chars = ['अ', 'आ', 'इ', 'ई', 'उ', 'ऊ', 'ए', 'ऐ', 'ओ', 'औ', 'क', 'ख', 'ग', 'घ', 'च', 'छ', 'ज', 'झ', 'ट', 'ठ', 'ड', 'ढ', 'त', 'थ', 'द', 'ध', 'न', 'प', 'फ', 'ब', 'भ', 'म', 'य', 'र', 'ल', 'व', 'श', 'ष', 'स', 'ह']
    # Tamil indicators
    tamil_chars = ['அ', 'ஆ', 'இ', 'ஈ', 'உ', 'ஊ', 'எ', 'ஏ', 'ஐ', 'ஒ', 'ஓ', 'ஔ', 'க', 'ங', 'ச', 'ஞ', 'ட', 'ண', 'த', 'ந', 'ப', 'ம', 'ய', 'ர', 'ல', 'வ', 'ழ', 'ள', 'ற', 'ன']
    # Odia indicators
    odia_chars = ['ଅ', 'ଆ', 'ଇ', 'ଈ', 'ଉ', 'ଊ', 'ଋ', 'ଏ', 'ଐ', 'ଓ', 'ଔ', 'କ', 'ଖ', 'ଗ', 'ଘ', 'ଙ', 'ଚ', 'ଛ', 'ଜ', 'ଝ', 'ଞ', 'ଟ', 'ଠ', 'ଡ', 'ଢ', 'ଣ', 'ତ', 'ଥ', 'ଦ', 'ଧ', 'ନ', 'ପ', 'ଫ', 'ବ', 'ଭ', 'ମ', 'ଯ', 'ର', 'ଲ', 'ଳ', 'ଵ', 'ଶ', 'ଷ', 'ସ', 'ହ']
    
    # Count characters from each language
    hindi_count = sum(1 for char in message if char in hindi_chars)
    tamil_count = sum(1 for char in message if char in tamil_chars)
    odia_count = sum(1 for char in message if char in odia_chars)
    
    # Determine language based on character count
    if hindi_count > tamil_count and hindi_count > odia_count and hindi_count > 0:
        return 'hindi'
    elif tamil_count > hindi_count and tamil_count > odia_count and tamil_count > 0:
        return 'tamil'
    elif odia_count > hindi_count and odia_count > tamil_count and odia_count > 0:
        return 'odia'
    else:
        return 'english'

def process_message(message): 
    # Detect language first
    detected_lang = detect_language(message)
    
    # Define intents for different languages
    intents = {
        'english': {
            "greeting": ["hello", "hi", "hey", "howdy", "greetings"],
            "farewell": ["bye", "goodbye", "see you", "later"],
            "thanks": ["thank", "thanks", "appreciate", "grateful"],
            "hours": ["hour", "open", "close", "time", "schedule"],
            "products": ["product", "offer", "sell", "item"],
            "price": ["price", "cost", "how much", "pricing"],
            "pregnancy_vaccines": ["pregnant", "pregnancy", "vaccine", "vaccination", "tetanus", "flu shot"],
            "stress_management": ["stress", "stressed", "anxiety", "pressure", "overwhelmed"],
            "bipolar_disorder": ["mood swing", "mood change", "bipolar", "energy", "manic", "depression"],
            "chickenpox": ["spots", "rash", "blisters", "chickenpox", "varicella", "fever spots"],
            "covid": ["covid", "coronavirus", "cough", "fever", "weak", "fatigue", "tired"],
            "insomnia": ["sleep", "insomnia", "cant sleep", "sleepless", "awake", "tired"],
            "malaria": ["malaria", "high fever", "chills", "headache", "mosquito", "nausea"],
            "pulmonary_hypertension": ["shortness of breath", "breathing difficulty", "chest pain", "dizziness"],
            "yellow_fever": ["yellow fever", "jaundice", "yellow eyes", "muscle pain", "travel fever"],
            "zika_virus": ["zika", "joint pain", "red eyes", "pregnant", "mosquito bite"]
        },
        'hindi': {
            "greeting": ["नमस्ते", "हैलो", "हाय", "प्रणाम"],
            "farewell": ["अलविदा", "बाय", "मिलते हैं"],
            "thanks": ["धन्यवाद", "शुक्रिया", "थैंक्स"],
            "stress_management": ["तनाव", "चिंता", "परेशानी", "दबाव"],
            "bipolar_disorder": ["मूड", "मानसिक", "डिप्रेशन", "उदासी"],
            "chickenpox": ["चेचक", "दाने", "फफोले", "बुखार"],
            "covid": ["कोरोना", "खांसी", "बुखार", "कमजोरी"],
            "insomnia": ["नींद", "अनिद्रा", "सो नहीं पा रहा"],
            "malaria": ["मलेरिया", "बुखार", "ठंड", "सिरदर्द"],
            "pregnancy_vaccines": ["गर्भावस्था", "टीका", "प्रेग्नेंट"]
        },
        'tamil': {
            "greeting": ["வணக்கம்", "ஹலோ", "வாங்க"],
            "farewell": ["பிரியாவிடை", "போய் வாங்க"],
            "thanks": ["நன்றி", "தாங்க்யூ"],
            "stress_management": ["மன அழுத்தம்", "கவலை", "டென்ஷன்"],
            "bipolar_disorder": ["மனநிலை", "மூட்", "டிப்ரெஷன்"],
            "chickenpox": ["சிக்கன்பாக்ஸ்", "புள்ளிகள்", "காய்ச்சல்"],
            "covid": ["கோவிட்", "காசி", "காய்ச்சல்", "சோர்வு"],
            "insomnia": ["தூக்கம்", "தூங்க முடியவில்லை"],
            "malaria": ["மலேரியா", "காய்ச்சல்", "குளிர்ச்சி"],
            "pregnancy_vaccines": ["கர்ப்பம்", "தடுப்பூசி"]
        },
        'odia': {
            "greeting": ["ନମସ୍କାର", "ହେଲୋ", "କେମିତି ଅଛ"],
            "farewell": ["ବିଦାୟ", "ଯାଅ"],
            "thanks": ["ଧନ୍ୟବାଦ", "ଥାଙ୍କ ୟୁ"],
            "stress_management": ["ମାନସିକ ଚାପ", "ଚିନ୍ତା", "ଟେନସନ"],
            "bipolar_disorder": ["ମନୋଭାବ", "ଡିପ୍ରେସନ"],
            "chickenpox": ["ଚିକେନପକ୍ସ", "ଦାଗ", "ଜ୍ୱର"],
            "covid": ["କୋଭିଡ", "କାଶି", "ଜ୍ୱର", "କ୍ଷୀଣତା"],
            "insomnia": ["ନିଦ୍ରା", "ଶୋଇପାରୁ ନାହିଁ"],
            "malaria": ["ମ୍ୟାଲେରିଆ", "ଜ୍ୱର", "ଥଣ୍ଡା"],
            "pregnancy_vaccines": ["ଗର୍ଭାବସ୍ଥା", "ଟିକା"]
        }
    } 

    responses = {
        'english': {
            "greeting": [
                "Hello! How can I assist you today?",
                "Hi there! What can I help you with?",
                "Hey! What brings you here today?"
            ],
            "farewell": [
                "Goodbye! Feel free to message again if you need anything.",
                "See you later! Have a great day!",
                "Take care! I'm here if you need more help."
            ],
            "thanks": [
                "You're welcome! Is there anything else I can help with?",
                "Glad I could help! Let me know if you need anything more.",
                "My pleasure! Don't hesitate to reach out again."
            ],
            "stress_management": [
                "Stress can be managed through breathing exercises, meditation, regular physical activity, and proper sleep. What usually causes stress for you?",
                "Start with 10 minutes daily of deep breathing or meditation, take short breaks from work, and maintain a fixed sleep schedule."
            ],
            "bipolar_disorder": [
                "Mood swings and sleep disturbances may indicate a mental health issue. Does this affect your daily life or work?",
                "Stress management, therapy, and consulting a psychiatrist is recommended. Family support will also help."
            ],
            "chickenpox": [
                "These sound like common chickenpox symptoms. Keep the child isolated, avoid scratching, maintain hydration.",
                "Consult a pediatrician if fever rises or blisters worsen."
            ],
            "covid": [
                "These could be mild COVID-19 symptoms. Isolate, monitor temperature and oxygen levels.",
                "Consult a doctor for testing. Seek emergency care if breathing difficulty develops."
            ],
            "insomnia": [
                "Sleep problems can be challenging. Improve sleep hygiene: avoid screens before bed, maintain a fixed sleep schedule.",
                "Consult a doctor if it continues for weeks."
            ],
            "malaria": [
                "Mosquito-borne disease like malaria or dengue is possible. Get a blood test urgently, rest, drink fluids.",
                "Consult a doctor immediately."
            ],
            "pregnancy_vaccines": [
                "Some vaccines like tetanus and influenza are safe during pregnancy. Always consult your gynecologist before taking any vaccine during pregnancy."
            ]
        },
        'hindi': {
            "greeting": [
                "नमस्ते! आज मैं आपकी कैसे सहायता कर सकता हूं?",
                "हैलो! आप कैसे हैं? मैं आपकी क्या मदद कर सकता हूं?"
            ],
            "farewell": [
                "अलविदा! यदि आपको कुछ और चाहिए तो फिर से संदेश भेजें।",
                "आपका दिन शुभ हो! मैं यहां हूं यदि आपको और मदद चाहिए।"
            ],
            "thanks": [
                "आपका स्वागत है! क्या कुछ और मदद चाहिए?",
                "खुशी हुई कि मैं मदद कर सका!"
            ],
            "stress_management": [
                "तनाव को सांस की तकनीकों, ध्यान, नियमित व्यायाम और उचित नींद से नियंत्रित किया जा सकता है।",
                "रोजाना 10 मिनट गहरी सांस लेने का अभ्यास करें, काम से छोटे ब्रेक लें और नियमित नींद का समय रखें।"
            ],
            "bipolar_disorder": [
                "मूड में बदलाव और नींद की समस्या मानसिक स्वास्थ्य की समस्या का संकेत हो सकती है।",
                "तनाव प्रबंधन, थेरेपी और मनोचिकित्सक से सलाह लेना उचित होगा। पारिवारिक सहयोग भी सहायक होगा।"
            ],
            "chickenpox": [
                "यह आमतौर पर चिकनपॉक्स के लक्षण हो सकते हैं। बच्चे को अलग रखें, खुजली से बचाएं।",
                "यदि बुखार बढ़े या फफोले बिगड़ें तो बाल रोग विशेषज्ञ से परामर्श लें।"
            ],
            "covid": [
                "यह हल्के COVID-19 के लक्षण लग रहे हैं। अलग रहें, तापमान और ऑक्सीजन मॉनिटर करें।",
                "परीक्षण के लिए डॉक्टर से सलाह लें।"
            ],
            "insomnia": [
                "नींद की समस्या के लिए: सोने से पहले फोन और स्क्रीन से दूरी बनाएं, नियमित नींद का समय तय करें।",
                "अगर समस्या हफ्तों तक जारी रहे तो डॉक्टर से परामर्श लें।"
            ],
            "malaria": [
                "मच्छर से फैलने वाली बीमारी (मलेरिया/डेंगू) की संभावना है। तुरंत रक्त जांच कराएं।",
                "आराम करें, पानी पिएं और डॉक्टर से परामर्श लें।"
            ],
            "pregnancy_vaccines": [
                "गर्भावस्था के दौरान कुछ टीके जैसे टेटनस और फ्लू सुरक्षित हैं।",
                "गर्भावस्था के दौरान कोई भी टीका या दवा लेने से पहले हमेशा अपने स्त्री रोग विशेषज्ञ से सलाह लें।"
            ]
        },
        'tamil': {
            "greeting": [
                "வணக்கம்! இன்று நான் உங்களுக்கு எப்படி உதவ முடியும்?",
                "ஹலோ! நீங்கள் எப்படி இருக்கிறீர்கள்? என்ன உதவி வேண்டும்?"
            ],
            "farewell": [
                "பிரியாவிடை! ஏதாவது தேவைப்பட்டால் மீண்டும் செய்தி அனுப்புங்கள்।",
                "நல்ல நாள்! மேலும் உதவி தேவைப்பட்டால் நான் இங்கே இருக்கிறேன்।"
            ],
            "thanks": [
                "உங்களை வரவேற்கிறேன்! வேறு ஏதாவது உதவி தேவையா?",
                "உதவ முடிந்ததில் மகிழ்ச்சி!"
            ],
            "stress_management": [
                "மன அழுத்தத்தை சுவாச பயிற்சிகள், தியானம், வழக்கமான உடல் செயல்பாடு மற்றும் முறையான தூக்கம் மூலம் நிர்வகிக்க முடியும்।",
                "தினமும் 10 நிமிடம் ஆழ்ந்த சுவாசம் அல்லது தியானம் செய்யுங்கள்।"
            ],
            "bipolar_disorder": [
                "மனநிலை மாற்றங்கள் மற்றும் தூக்கக் குறைபாடு மனநல பிரச்சனைகளைக் குறிக்கலாம்।",
                "மன அழுத்த மேலாண்மை, மனநல ஆலோசனை மற்றும் சைகியாட்ரிஸ்ட் பார்வை பரிந்துரைக்கப்படுகிறது।"
            ],
            "chickenpox": [
                "இது சிக்கன்பாக்ஸ் பொதுவான அறிகுறிகள் இருக்கலாம். குழந்தையை தனித்து வைத்திருங்கள்।",
                "காய்ச்சல் அதிகரித்தால் குழந்தை மருத்துவ நிபுணரை அணுகுங்கள்।"
            ],
            "covid": [
                "இது மிதமான COVID-19 அறிகுறிகள் போல் இருக்கலாம். தனித்து இருக்கவும்।",
                "சோதனைக்காக மருத்துவரை அணுகவும்।"
            ],
            "insomnia": [
                "தூக்கத்தை மேம்படுத்த: தூங்குவதற்கு முன் ஃபோன் பயன்படுத்தாதீர்கள்।",
                "வாரங்களாக தொடர்ந்தால் மருத்துவரை அணுகவும்।"
            ],
            "malaria": [
                "இது ஈரப்பத மத்தியில் பரவக்கூடிய நோய் (மலேரியா/டெங்கு) வாய்ப்பு இருக்கலாம்।",
                "உடனடி ரத்த பரிசோதனை செய்யவும்।"
            ],
            "pregnancy_vaccines": [
                "கர்ப்ப காலத்தில் சில தடுப்பூசிகள் பாதுகாப்பானவை।",
                "கர்ப்ப காலத்தில் எந்த தடுப்பூசி அல்லது மருந்து எடுப்பதற்கு முன்பும் உங்கள் மகளிர் நல மருத്துவரை அணுகவும்।"
            ]
        },
        'odia': {
            "greeting": [
                "ନମସ୍କାର! ଆଜି ମୁଁ ଆପଣଙ୍କୁ କିପରି ସାହାଯ୍ୟ କରିପାରିବି?",
                "ହେଲୋ! ଆପଣ କେମିତି ଅଛନ୍ତି? କଣ ସାହାଯ୍ୟ ଦରକାର?"
            ],
            "farewell": [
                "ବିଦାୟ! ଯଦି କିଛି ଦରକାର ହୁଏ ତେବେ ପୁଣି ମେସେଜ କରନ୍ତୁ।",
                "ଆପଣଙ୍କର ଦିନ ଶୁଭ ହେଉ! ଅଧିକ ସାହାଯ୍ୟ ଦରକାର ହେଲେ ମୁଁ ଏଠାରେ ଅଛି।"
            ],
            "thanks": [
                "ଆପଣଙ୍କୁ ସ୍ୱାଗତ! ଆଉ କିଛି ସାହାଯ୍ୟ ଦରକାର?",
                "ସାହାଯ୍ୟ କରିପାରି ଖୁସି ଲାଗିଲା!"
            ],
            "stress_management": [
                "ମାନସିକ ଚାପକୁ ସ୍ୱାସ ପ୍ରସ୍ୱାସ, ଧ୍ୟାନ, ନିୟମିତ ବ୍ୟାୟାମ ଏବଂ ଉଚିତ ନିଦ୍ରା ଦ୍ୱାରା ନିୟନ୍ତ୍ରଣ କରାଯାଇପାରେ।",
                "ରୋଜ ୧୦ ମିନିଟ ଗଭୀର ସ୍ୱାସ ଅଭ୍ୟାସ କରନ୍ତୁ।"
            ],
            "bipolar_disorder": [
                "ମନୋଭାବ ପରିବର୍ତ୍ତନ ଏବଂ ନିଦ୍ରା ବିକଳ୍ପ ମାନସିକ ସ୍ୱାସ୍ଥ୍ୟ ସମସ୍ୟାର ସୂଚନା ହୋଇପାରେ।",
                "ଚାପ ପରିଚାଳନା, ଥେରାପି ଏବଂ ସାଇକିଆଟ୍ରିସ୍ଟ ସହ ପରାମର୍ଶ ସୁପାରିସ୍।"
            ],
            "chickenpox": [
                "ଏହା ସାଧାରଣ ଚିକେନ୍ପକ୍ସ ଲକ୍ଷଣ ହୋଇପାରେ। ଶିଶୁକୁ ବିଭକ୍ତ କରନ୍ତୁ।",
                "ଜ୍ୱର ବଢ଼ିଲେ ପେଡିଆଟ୍ରିସିଆନ୍ ସହ ପରାମର୍ଶ।"
            ],
            "covid": [
                "ଏହା ସାଧାରଣ COVID-19 ଲକ୍ଷଣ ହୋଇପାରେ। ବିଭକ୍ତ ରହନ୍ତୁ।",
                "ପରୀକ୍ଷା ପାଇଁ ଡାକ୍ତରଙ୍କୁ ଦେଖନ୍ତୁ।"
            ],
            "insomnia": [
                "ନିଦ୍ରାର ସ୍ୱାସ୍ଥ୍ୟ ସୁଧାରଣା ପାଇଁ: ରାତିରେ ଫୋନ୍ ବ୍ୟବହାର ବନ୍ଦ କରନ୍ତୁ।",
                "ସପ୍ତାହ ଧରି ଚାଲିଲେ ଡାକ୍ତରଙ୍କୁ ଦେଖନ୍ତୁ।"
            ],
            "malaria": [
                "ଏହା ମାଛର ଦ୍ୱାରା ସଂକ୍ରମିତ ରୋଗ (ମ୍ୟାଲେରିଆ/ଡେଙ୍ଗୁ) ହେବା ସମ୍ଭାବନା ଅଛି।",
                "ତତ୍କାଳ ରକ୍ତ ପରୀକ୍ଷା କରାନ୍ତୁ।"
            ],
            "pregnancy_vaccines": [
                "ଗର୍ଭାବସ୍ଥାରେ କିଛି ଟିକା ସୁରକ୍ଷିତ।",
                "ଗର୍ଭାବସ୍ଥାରେ କୌଣସି ଟିକା ନେବା ପୂର୍ବରୁ ସର୍ବଦା ଆପଣଙ୍କ ସ୍ତ୍ରୀରୋଗ ବିଶେଷଜ୍ଞଙ୍କ ସହ ପରାମର୍ଶ କରନ୍ତୁ।"
            ]
        }
    } 
     
    # Get intents and responses for detected language
    current_intents = intents.get(detected_lang, intents['english'])
    current_responses = responses.get(detected_lang, responses['english'])
    
    # Find the best matching intent 
    best_match = None 
    highest_score = 0 
     
    for intent, phrases in current_intents.items(): 
        for phrase in phrases: 
            score = fuzz.partial_ratio(message.lower(), phrase.lower()) 
            if score > highest_score and score > 70:  # 70% match threshold 
                highest_score = score 
                best_match = intent 
     
    if best_match and best_match in current_responses: 
        return random.choice(current_responses[best_match]) 
    else: 
        # Return fallback message in appropriate language
        fallback_messages = {
            'english': "I'm not sure I understand. Could you rephrase or ask for 'help' to see what I can do?",
            'hindi': "मुझे समझ नहीं आया। क्या आप इसे दूसरे तरीके से कह सकते हैं या 'help' टाइप कर सकते हैं?",
            'tamil': "எனக்கு புரியவில்லை. தயவுசெய்து வேறு வழியில் கேளுங்கள் அல்லது 'help' என்று டைப் செய்யுங்கள்?",
            'odia': "ମୁଁ ବୁଝିପାରିଲି ନାହିଁ। ଦୟାକରି ଅନ୍ୟ ଉପାୟରେ କୁହନ୍ତୁ କିମ୍ବା 'help' ଟାଇପ୍ କରନ୍ତୁ?"
        }
        return fallback_messages.get(detected_lang, fallback_messages['english']) 
 
app = Flask(__name__) 
 
@app.route("/webhook", methods=["POST"]) 
def webhook(): 
    # Get incoming message details 
    incoming_msg = request.values.get('Body', '').strip() 
    sender = request.values.get('From', '') 
     
    # Create a response object 
    resp = MessagingResponse() 
     
    # Process the message using fuzzy matching 
    response_text = process_message(incoming_msg) 
    resp.message(response_text) 
     
    return str(resp) 
 
if __name__ == "__main__": 
    app.run(debug=True) 