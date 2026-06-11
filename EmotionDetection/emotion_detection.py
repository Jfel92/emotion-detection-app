import requests
import json

def emotion_detector(text_to_analyze):
    """
    Analiza el texto enviado utilizando la API de Watson NLP Emotion Block
    y devuelve un diccionario formateado con los puntajes de las emociones
    y la emoción dominante.
    """
    url = 'https://sn-watson-emotion.labs.skills.network/v1/watson.runtime.nlp.v1/NlpService/EmotionPredict'
    headers = {"grpc-metadata-mm-model-id": "emotion_aggregated-workflow_lang_en_stock"}
    myobj = { "raw_document": { "text": text_to_analyze } }
    
    response = requests.post(url, json=myobj, headers=headers)
    
    # Manejo básico para prevenir errores antes del manejo formal del código 400
    if response.status_code == 400:
        return {
            'anger': None, 'disgust': None, 'fear': None, 
            'joy': None, 'sadness': None, 'dominant_emotion': None
        }
        
    formatted_response = json.loads(response.text)
    emotion_predictions = formatted_response['emotionPredictions'][0]['emotion']
    
    emotions_dict = {
        'anger': emotion_predictions['anger'],
        'disgust': emotion_predictions['disgust'],
        'fear': emotion_predictions['fear'],
        'joy': emotion_predictions['joy'],
        'sadness': emotion_predictions['sadness']
    }
    
    dominant_emotion = max(emotions_dict, key=emotions_dict.get)
    emotions_dict['dominant_emotion'] = dominant_emotion
    
    return emotions_dict
