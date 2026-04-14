# 🍕 AI Restaurant WhatsApp Bot

Un assistente virtuale intelligente per ristoranti, integrato direttamente su WhatsApp. 
Questo bot non si limita a rispondere a comandi preimpostati, ma utilizza l'Intelligenza Artificiale per comprendere le richieste dei clienti in linguaggio naturale (es. prenotazioni complesse, domande su intolleranze alimentari, orari).

## 🚀 Funzionalità
* **Integrazione WhatsApp:** Comunica direttamente tramite chat grazie all'API di Twilio.
* **Intelligenza Artificiale:** Comprende il contesto e risponde in modo umano e accogliente tramite Google Gemini 1.5 Flash.
* **Sicurezza:** Gestione delle chiavi API tramite variabili d'ambiente (`.env`).

## 🛠️ Tecnologie Utilizzate
* **Python 3**
* **Flask** (Server Web per gestire i Webhook)
* **Twilio API** (Ponte ufficiale per WhatsApp)
* **Google Generative AI** (LLM per l'elaborazione del testo)
* **Ngrok** (Per il testing in locale)

## 💻 Come testarlo in locale

1. **Clona questo repository:**
   ```bash
   git clone [https://github.com/TUO-USERNAME/whatsapp-bot-ristorante.git](https://github.com/TUO-USERNAME/whatsapp-bot-ristorante.git)
   cd whatsapp-bot-ristorante