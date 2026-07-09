import datetime
import random
import time
import pandas as pd


MOCK_DATA = [
    "Wow, this new update is absolutely amazing! Best experience ever.",
    "I hate this product so much. It broke immediately. Absolute garbage!!",
    "You people are total idiots, go delete your account.",
    "Can someone please tell me how to reset my password? Thanks.",
    "This is fine, nothing special but it works okay.",
    "Shut up you annoying fool, nobody asked you.",
]

def generate_live_stream_data(analyzer):
    logs = []
    # Generate mock log database for the last 7 days
    base_time = datetime.datetime.now()
    for i in range(100):
        text = random.choice(MOCK_DATA)
        analysis = analyzer.analyze_comment(text)
        
        # Randomize historical timestamps
        random_hour_offset = random.randint(0, 168)
        analysis['timestamp'] = base_time - datetime.timedelta(hours=random_hour_offset)
        logs.append(analysis)
        
    return pd.DataFrame(logs)