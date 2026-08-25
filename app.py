from flask import Flask, request, jsonify
from flask_cors import CORS
from src.agent import GenerousGeorgeAgent

app = Flask(__name__)
CORS(app)  # Allow frontend to communicate with backend

# Initialize the agent once on startup
agent = GenerousGeorgeAgent()

@app.route('/health', methods=['GET'])
def health_check():
    return jsonify({"status": "healthy", "agent": "GenerousGeorge"}), 200

@app.route('/api/agent/route', methods=['POST'])
def chat_endpoint():
    data = request.json
    user_message = data.get('message', '')
    user_name = data.get('name', 'Friend')
    
    if not user_message:
        return jsonify({"error": "No message provided"}), 400

    # Log the interaction (Observability)
    print(f"Incoming query from {user_name}: {user_message}")

    # Get response from the agent
    response_text = agent.generate_response(user_message)
    
    return jsonify({
        "response": response_text,
        "agent_id": "george-v1"
    })

if __name__ == '__main__':
    print("Generous George AI Server running on http://localhost:5000")
    # host='0.0.0.0' opens the door to outside connections
    app.run(host='0.0.0.0', debug=True, port=5000)
