import requests
import json
def emotion_detector(text_to_analyze):
    url = 'https://sn-watson-emotion.labs.skills.network/v1/watson.runtime.nlp.v1/NlpService/EmotionPredict'
    headers = {"grpc-metadata-mm-model-id": "emotion_aggregated-workflow_lang_en_stock"}
    input_obj = { "raw_document": { "text": text_to_analyze } }


    response = requests.post(url, json = input_obj, headers=headers)
    formatted_response = json.loads(response.text)
    result = {}
    for emotion, value in formatted_response['emotionPredictions'][0]["emotion"].items():
       result[emotion] = value
    result['dominant_emotion'] = max(
        formatted_response['emotionPredictions'][0]["emotion"].items(), 
        key=lambda item: item[1])[0]
    return result
