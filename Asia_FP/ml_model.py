from sklearn.naive_bayes import MultinomialNB
from sklearn.feature_extraction.text import CountVectorizer

# Training data
training_data = [
    ("network is down", "Network"),
    ("no internet connection", "Network"),
    ("wifi not working", "Network"),
    ("cannot connect to server", "Network"),
    ("slow internet speed", "Network"),
    ("computer won't turn on", "Hardware"),
    ("keyboard not working", "Hardware"),
    ("monitor is broken", "Hardware"),
    ("mouse not responding", "Hardware"),
    ("printer is jammed", "Hardware"),
    ("application crashed", "Software"),
    ("software not responding", "Software"),
    ("system error occurred", "Software"),
    ("blue screen of death", "Software"),
    ("program keeps freezing", "Software"),
    ("unauthorized access detected", "Security"),
    ("suspicious login attempt", "Security"),
    ("virus detected", "Security"),
    ("malware found", "Security"),
    ("account was hacked", "Security"),
    ("internet randomly disconnects", "Network"),
    ("high ping detected", "Network"),
    ("router is offline", "Network"),
    ("headset has no sound", "Hardware"),
    ("usb port not working", "Hardware"),
    ("monitor flickering", "Hardware")
]

texts = [item[0] for item in training_data]
labels = [item[1] for item in training_data]

vectorizer = CountVectorizer()
X = vectorizer.fit_transform(texts)

model = MultinomialNB()
model.fit(X, labels)

def predict_incident(description):
    input_vector = vectorizer.transform([description])
    prediction = model.predict(input_vector)
    return prediction[0]
