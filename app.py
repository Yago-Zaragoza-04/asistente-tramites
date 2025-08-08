from flask import Flask, render_template, request, jsonify
from langchain_community.llms import Ollama

app = Flask(__name__)

# Inicializar Ollama
llm = Ollama(model="llama2")

# Definir estados y respuestas básicas
conversation_states = {
    "inicio": {
        "prompt": "¿En qué trámite puedo ayudarle hoy?",
        "context": "Eres un asistente amable que ayuda a adultos mayores con trámites. Debes ser paciente y claro."
    },
    "identificar_tramite": {
        "prompt": "Entiendo. Por favor, cuénteme más sobre el trámite que necesita realizar.",
        "context": "Proporciona información detallada y paso a paso sobre el trámite solicitado."
    }
}

current_state = "inicio"

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/chat', methods=['POST'])
def chat():
    try:
        global current_state
        user_message = request.json['message']
        state_data = conversation_states[current_state]
        
        # Crear prompt con contexto
        prompt = f"""
        Contexto: {state_data['context']}
        Estado actual: {state_data['prompt']}
        Usuario: {user_message}
        Asistente:"""
        
        # Obtener respuesta de Ollama
        response = llm.invoke(prompt)
        
        if current_state == "inicio":
            current_state = "identificar_tramite"
        
        return jsonify({'response': response})
    except Exception as e:
        return jsonify({'response': f'Ha ocurrido un error: {str(e)}'}), 500

if __name__ == '__main__':
    app.run(debug=True)
