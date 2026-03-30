def sum(n):
    if n == 1:
        return 1
    return n + sum(n-1)

print(sum(10))

def fib(n):
    if n==1 or n==2:
        return 1
    return fib(n-1) + fib(n-2)

for i in range(1, 11):
    print(fib(i), end=", ")
print("\n")
print(fib(i))



def is_prime(n, i=3):
    if n <=2:
        return n==2
    if n % 2 ==0:
        return False
    if n % i == 0:
        return False
    if i * i > n:
        return True
    return is_prime(n, i+2)

print(is_prime(23))  # T
print(is_prime(24))  # F
print(is_prime(29))  # T
print(is_prime(33))  # F
print(is_prime(25))  # F


def facto(n):
    if n == 1:
        return 1
    return n * facto(n-1)

print(facto(5))


def memo(f):
    cache = {}
    def memoized(n):
        if n not in cache:
            cache[n] = f(n)
        return cache[n]
    return memoized


@memo
def fib(n):
    if n == 1:
        return 0
    if n == 2:
        return 1
    return fib(n-1) + fib(n-2)

print(fib(5))

def fib(n):
    def helper(n):
        if n == 0:
            return (0, 1)
        a, b = helper(n // 2)
        c = a * (2*b - a)
        d = a*a + b*b
        if n % 2 == 0:
            return (c, d)
        else:
            return (d, c + d)

    return helper(n)[0]

print("="*10)

print(fib(5))


class Node:
    def __init__(self, value):
        self.value = value
        self.next = None

class Queue:
    def __init__(self):
        self.front = None
        self.rear = None

    def enqueue(self, value):
        new_node = Node(value)
        if self.rear is None:
            self.front = self.rear = new_node
            return
        self.rear.next = new_node
        self.rear = new_node

    def dequeue(self):
        if self.front is None:
            raise Exception("Queue is empty")
        value = self.front.value
        self.front = self.front.next
        if self.front is None:
            self.rear = None
        return value

queue = Queue()
queue.enqueue(1)
queue.enqueue(2)
queue.enqueue(3)
print(queue.dequeue())  # 1
print(queue.dequeue())  # 2
print(queue.dequeue())  # 3





# def tokenize(text_str, lang='en'):
#     sentence_splitters_languages = {
#         'en': {'.', '!', '?'},
#         'hi': {'.', '!', '?', '।'},
#         'te': {'.', '!', '?', '।'},
#         'ta': {'.', '!', '?', '।'},
#         'kn': {'.', '!', '?', '।'},
#         'ml': {'.', '!', '?', '।'},
#         'gu': {'.', '!', '?', '।'},
#         'bn': {'.', '!', '?', '।'},
#     }

#     sentence_splitters = sentence_splitters_languages.get(lang, {'.', '!', '?'})
#     sentences = []
#     current_sentence = []

#     for char in text_str:
#         current_sentence.append(char)
#         if char in sentence_splitters:
#             sentences.append(''.join(current_sentence).strip())
#             current_sentence = []

#     if current_sentence:
#         sentences.append(''.join(current_sentence).strip())

#     return sentences


import re

def tokenize(text_str, lang='en'):
    sentence_splitters_languages = {
        'en': r'[.!?]',
        'hi': r'[.!?।]',
        'te': r'[.!?।]',
        'ta': r'[.!?।]',
        'kn': r'[.!?।]',
        'ml': r'[.!?।]',
        'gu': r'[.!?।]',
        'bn': r'[.!?।]',
    }

    sentence_splitter_pattern = sentence_splitters_languages.get(lang, r'[.!?]')
    sentences = re.split(f'({sentence_splitter_pattern})', text_str)

    # Combine splitters with their preceding sentences
    result = []
    for i in range(0, len(sentences) - 1, 2):
        result.append((sentences[i] + sentences[i + 1]).strip())

    # Handle any remaining text
    if len(sentences) % 2 != 0:
        result.append(sentences[-1].strip())

    return result


text_str = "You can use different GitHub accounts for Copilot per VS Code workspace or profile. This is useful if you use Copilot with different accounts for work and personal projects, or if you want to use different accounts for different extensions that use GitHub authentication."
text_hi = "आप विभिन्न GitHub खातों का उपयोग कर सकते हैं Copilot के लिए प्रति VS Code कार्यक्षेत्र या प्रोफ़ाइल। यह उपयोगी है यदि आप Copilot का उपयोग करते हैं विभिन्न खातों के साथ काम और व्यक्तिगत परियोजनाओं के लिए, या यदि आप अलग-अलग खातों का उपयोग करना चाहते हैं विभिन्न एक्सटेंशन के लिए जो GitHub प्रमाणीकरण का उपयोग करते हैं।"
text_te = "మీరు వేర్వేరు GitHub ఖాతాలను ఉపయోగించవచ్చు Copilot కోసం ప్రతి VS Code వర్క్‌స్పేస్ లేదా ప్రొఫైల్. ఇది ఉపయోగకరంగా ఉంటుంది మీరు Copilot ఉపయోగిస్తారు వేర్వేరు ఖాతాలతో పని మరియు వ్యక్తిగత ప్రాజెక్టుల కోసం, లేదా మీరు వేర్వేరు ఖాతాలను ఉపయోగించాలనుకుంటే వేర్వేరు ఎక్స్‌టెన్షన్‌ల కోసం GitHub ప్రమాణీకరణను ఉపయోగిస్తాయి."
text_ta = "நீங்கள் வெவ்வேறு GitHub கணக்குகளை பயன்படுத்தலாம் Copilot க்கான ஒவ்வொரு VS Code வேலைப்பகுதி அல்லது சுயவிவரத்திற்கும். இது பயனுள்ளதாக இருக்கும் நீங்கள் Copilot பயன்படுத்துகிறீர்கள் வெவ்வேறு கணக்குகளுடன் வேலை மற்றும் தனிப்பட்ட திட்டங்களுக்கு, அல்லது நீங்கள் வெவ்வேறு கணக்குகளை பயன்படுத்த விரும்பினால் வெவ்வேறு நீட்சிகளுக்கு GitHub அங்கீகாரத்தை பயன்படுத்துகிறது."
text_kn = "ನೀವು ವಿಭಿನ್ನ GitHub ಖಾತೆಗಳನ್ನು ಬಳಸಬಹುದು Copilot ಗಾಗಿ ಪ್ರತಿ VS Code ಕಾರ್ಯಕ್ಷೇತ್ರ ಅಥವಾ ಪ್ರೊಫೈಲ್. ಇದು ಉಪಯುಕ್ತವಾಗಿದೆ ನೀವು Copilot ಬಳಸುತ್ತೀರಿ ವಿಭಿನ್ನ ಖಾತೆಗಳಿಂದ ಕೆಲಸ ಮತ್ತು ವೈಯಕ್ತಿಕ ಯೋಜನೆಗಳಿಗೆ, ಅಥವಾ ನೀವು ವಿಭಿನ್ನ ಖಾತೆಗಳನ್ನು ಬಳಸಲು ಬಯಸಿದರೆ ವಿಭಿನ್ನ ವಿಸ್ತರಣೆಗಳಿಗೆ GitHub ಪ್ರಮಾಣೀಕರಣವನ್ನು ಬಳಸುತ್ತದೆ."
text_ml = "നിങ്ങൾ വ്യത്യസ്ത GitHub അക്കൗണ്ടുകൾ ഉപയോഗിക്കാം Copilot വേണ്ടി ഓരോ VS Code വർക്ക്സ്പേസ് അല്ലെങ്കിൽ പ്രൊഫൈലിനും. ഇത് ഉപയോഗപ്രദമാണ് നിങ്ങൾ Copilot ഉപയോഗിക്കുന്നു വ്യത്യസ്ത അക്കൗണ്ടുകളുമായി ജോലി ചെയ്യാനും വ്യക്തിഗത പദ്ധതികൾക്കും, അല്ലെങ്കിൽ നിങ്ങൾ വ്യത്യസ്ത അക്കൗണ്ടുകൾ ഉപയോഗിക്കാൻ ആഗ്രഹിക്കുന്നുവെങ്കിൽ വ്യത്യസ്ത എക്സ്റ്റൻഷനുകൾക്ക് GitHub പ്രമാണീകരണം ഉപയോഗിക്കുന്നു."
text_gu = "તમે વિવિધ GitHub ખાતાઓનો ઉપયોગ કરી શકો છો Copilot માટે દરેક VS Code વર્કસ્પેસ અથવા પ્રોફાઇલ. આ ઉપયોગી છે જો તમે Copilot નો ઉપયોગ કરો છો વિવિધ ખાતાઓ સાથે કામ અને વ્યક્તિગત પ્રોજેક્ટ્સ માટે, અથવા જો તમે વિવિધ ખાતાઓનો ઉપયોગ કરવા માંગો છો વિવિધ એક્સ્ટેંશન્સ માટે GitHub પ્રમાણિકરણનો ઉપયોગ કરે છે."
text_bn = "আপনি বিভিন্ন GitHub অ্যাকাউন্ট ব্যবহার করতে পারেন Copilot জন্য প্রতি VS Code ওয়ার্কস্পেস বা প্রোফাইল. এটি উপকারী যদি আপনি Copilot ব্যবহার করেন বিভিন্ন অ্যাকাউন্ট সহ কাজ এবং ব্যক্তিগত প্রকল্পের জন্য, অথবা আপনি বিভিন্ন অ্যাকাউন্ট ব্যবহার করতে চান বিভিন্ন এক্সটেনশন জন্য GitHub প্রমাণীকরণ ব্যবহার করে।"

print(tokenize(text_str))
print(tokenize(text_hi, lang='hi'))
print(tokenize(text_te, lang='te'))
print(tokenize(text_ta, lang='ta'))
print(tokenize(text_kn, lang='kn'))
print(tokenize(text_ml, lang='ml'))
print(tokenize(text_gu, lang='gu'))
print(tokenize(text_bn, lang='bn'))

print(len(tokenize(text_str, lang='en')) == len(tokenize(text_hi, lang='hi')))
print(len(tokenize(text_str, lang='en')) == len(tokenize(text_te, lang='te')))
print(len(tokenize(text_str, lang='en')) == len(tokenize(text_ta, lang='ta')))
print(len(tokenize(text_str, lang='en')) == len(tokenize(text_kn, lang='kn')))
print(len(tokenize(text_str, lang='en')) == len(tokenize(text_ml, lang='ml')))
print(len(tokenize(text_str, lang='en')) == len(tokenize(text_gu, lang='gu')))
print(len(tokenize(text_str, lang='en')) == len(tokenize(text_bn, lang='bn')))



