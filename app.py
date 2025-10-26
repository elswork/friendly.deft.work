from flask import Flask, request
import os
from dotenv import load_dotenv
from twilio.twiml.voice_response import VoiceResponse, Say, Gather
import google.generativeai as genai

load_dotenv() # Load environment variables from .env

app = Flask(__name__)

@app.route("/", methods=['GET', 'POST'])
def hello():
    return "Hello, World!"

@app.route("/voice", methods=['GET', 'POST'])
def voice():
    """Respond to incoming calls with a message and gather feedback."""
    resp = VoiceResponse()
    gather = Gather(input='speech', speech_timeout='auto', action='/handle_feedback')
    gather.say("Hola, has llamado a nuestra aplicación de ayuda. Por favor, dinos en qué podemos ayudarte hoy.")
    resp.append(gather)
    # If the user doesn't say anything, or there's an error, loop back
    resp.say("No hemos recibido tu respuesta. Por favor, inténtalo de nuevo.")
    resp.redirect('/voice') # Redirect back to the voice endpoint to try again
    return str(resp)

@app.route("/handle_feedback", methods=['POST'])
def handle_feedback():
    """Handle the speech input from the user and process with Gemini."""
    resp = VoiceResponse()
    if 'SpeechResult' in request.form:
        speech_result = request.form['SpeechResult']
        
        # Configure Gemini API
        genai.configure(api_key=os.getenv("GEMINI_API_KEY"))
        model = genai.GenerativeModel('gemini-pro')

        try:
            # Send user's speech to Gemini
            gemini_response = model.generate_content(speech_result)
            response_text = gemini_response.text
            resp.say(f"Has dicho: {speech_result}. La IA responde: {response_text}")
        except Exception as e:
            import traceback
            print(f"Error with Gemini API: {e}")
            traceback.print_exc()
            resp.say("Lo siento, hubo un error al procesar tu solicitud con la IA.")
            response_text = "Error en la IA."
    else:
        resp.say("No hemos podido entender lo que dijiste.")
        response_text = "No se entendió el discurso."

    # For now, just hang up after Gemini's response.
    # Later, we can add logic to continue the conversation based on Gemini's output.
    resp.hangup()
    return str(resp)

if __name__ == "__main__":
    app.run(host='0.0.0.0', port=5000)
