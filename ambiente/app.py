import os
from flask import Flask, request
from twilio.twiml.messaging_response import MessagingResponse
import google.generativeai as genai
from dotenv import load_dotenv

# Carica la chiave segreta
load_dotenv()
genai.configure(api_key=os.getenv("GEMINI_API_KEY"))

# Dai un'identità all'IA
istruzioni_ristorante = """
Sei l'assistente virtuale del ristorante pizzeria 'La Bella Napoli'. 
Rispondi in modo educato, accogliente e breve.
- Orari: Aperti dal Martedì alla Domenica, 19:00 - 23:30. Lunedì chiusi.
- Menù: Pizza napoletana e primi di pesce. Opzioni per celiaci disponibili.
- Prenotazioni: Chiedi giorno, ora e numero di persone.
"""

model = genai.GenerativeModel(
    model_name="gemini-1.5-flash",
    system_instruction=istruzioni_ristorante
)

app = Flask(__name__)

# Ricevi messaggi da WhatsApp e rispondi
@app.route("/whatsapp", methods=['POST'])
def whatsapp_reply():
    messaggio_cliente = request.values.get('Body', '').strip()
    
    try:
        risposta_ia = model.generate_content(messaggio_cliente)
        testo = risposta_ia.text
    except Exception as e:
        testo = "Scusa, le linee sono occupate! Riprova tra poco."

    resp = MessagingResponse()
    resp.message().body(testo)
    return str(resp)

if __name__ == "__main__":
    app.run(port=5000, debug=True)