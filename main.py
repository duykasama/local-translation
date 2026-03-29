import logging
from fastapi import FastAPI
from models.translation_request import TranslationRequest
from translator import Translator
from utils import setup_logging

setup_logging()
translator = Translator()
app = FastAPI()
logger = logging.getLogger(__name__)
logger.info("App started")

@app.post("/translate")
def translate_texts(request: TranslationRequest | None = None):
    translations = translator.translate(request.texts)
    #translations = ['hehe'] * len(request.texts)
    #logger.info(f'translated from "{text}" to "{translation}"')
    return {'translated_texts': translations, 'source_lang': 'en', 'target_lang':  'vi'}

