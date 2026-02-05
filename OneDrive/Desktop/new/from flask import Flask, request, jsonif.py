from flask import Flask, request, jsonify, render_template_string
import re # Imported for simple pattern matching

app = Flask(__name__)

# --- 1. The HTML & CSS (Kept consistent with E-Gov Theme) ---
html_code = """
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>E-Governance AI Assistant</title>
    <style>
        body { font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif; background-color: #e9eff5; display: flex; justify-content: center; height: 100vh; margin: 0; align-items: center;}
        
        .chat-container { 
            width: 450px; 
            background: #fff; 
            border-radius: 10px; 
            box-shadow: 0 4px 15px rgba(0,0,0,0.15); 
            padding: 20px; 
            display: flex; 
            flex-direction: column; 
            height: 650px; 
            border-top: 5px solid #0056b3; 
        }
        
        h3 { text-align: center; color: #0056b3; margin-top: 0; margin-bottom: 5px; }
        .subtitle { text-align: center; color: #666; font-size: 0.9em; margin-bottom: 20px; border-bottom: 1px solid #eee; padding-bottom: 10px;}

        #chat-box { flex-grow: 1; overflow-y: auto; border: 1px solid #e1e1e1; padding: 15px; margin-bottom: 15px; border-radius: 8px; background: #f9f9f9; }
        
        .user-msg { text-align: right; color: #fff; background-color: #0056b3; padding: 10px 14px; border-radius: 15px 15px 0 15px; margin: 8px 0; display: inline-block; max-width: 80%; float: right; clear: both; font-size: 14px; }
        .bot-msg { text-align: left; color: #333; background-color: #e4e6eb; padding: 10px 14px; border-radius: 15px 15px 15px 0; margin: 8px 0; display: inline-block; max-width: 80%; float: left; clear: both; font-size: 14px; }
        
        /* Formatting for lists inside chat */
        .bot-msg ul { margin: 5px 0; padding-left: 20px; }
        .bot-msg li { margin-bottom: 5px; }

        .input-area { display: flex; gap: 8px; }
        input { flex-grow: 1; padding: 12px; border: 1px solid #ccc; border-radius: 20px; outline: none; transition: border 0.3s; }
        input:focus { border-color: #0056b3; }
        button { padding: 10px 20px; background: #0056b3; color: white; border: none; border-radius: 20px; font-weight: bold; cursor: pointer; transition: background 0.2s; }
        button:hover { background: #004494; }
    </style>
</head>
<body>

<div class="chat-container">
    <h3>Decentralized E-Gov</h3>
    <div class="subtitle">AI Citizen Support</div>
    <div id="chat-box">
        <div style="clear:both">
            <p class="bot-msg"><b>System:</b> Welcome. I can help you with:<br>
            1. Creating a Digital Identity<br>
            2. Document Verification<br>
            3. Filing & Tracking Complaints<br>
            How can I assist you today?</p>
        </div>
    </div>
    <div class="input-area">
        <input type="text" id="userInput" placeholder="Type your query..." onkeypress="handleEnter(event)">
        <button onclick="sendMessage()">Send</button>
    </div>
</div>

<script>
    function handleEnter(event) {
        if (event.key === "Enter") sendMessage();
    }

    function sendMessage() {
        var input = document.getElementById("userInput");
        var message = input.value;
        if (message.trim() === "") return;

        var chatBox = document.getElementById("chat-box");
        chatBox.innerHTML += `<div style="clear:both"><p class="user-msg">${message}</p></div>`;

        fetch("/get_response", {
            method: "POST",
            body: new URLSearchParams({ "msg": message }),
            headers: { "Content-Type": "application/x-www-form-urlencoded" }
        })
        .then(response => response.json())
        .then(data => {
            chatBox.innerHTML += `<div style="clear:both"><p class="bot-msg"><b>System:</b> ${data.response}</p></div>`;
            chatBox.scrollTop = chatBox.scrollHeight;
        });

        input.value = "";
        chatBox.scrollTop = chatBox.scrollHeight;
    }
</script>

</body>
</html>
"""

# --- 2. The Python Logic (Updated for Specific Tasks) ---

def get_bot_response(user_input):
    user_input = user_input.lower()
    
    # --- TASK: COMPLAINT STATUS TRACKING ---
    # Logic: If user types a number (Complaint ID), return a status.
    # Regex checks for a string of digits (e.g., "12345")
    if re.search(r'\b\d{4,6}\b', user_input): 
        return "<b>Status Check:</b> Complaint ID recognized.<br>Current Status: <b style='color:orange'>In Progress</b>.<br>Expected Resolution: 48 Hours."

    # --- TASK: GENERAL QUERIES ---
    
    # Query: "How do I create a digital identity?"
    if "create" in user_input and ("identity" in user_input or "did" in user_input):
        return ("To create your Digital Identity (DID):<br>"
                "1. Go to the 'Register' tab.<br>"
                "2. Upload a proof of ID (Passport/ID Card).<br>"
                "3. Perform facial verification.<br>"
                "Your unique DID will be generated on the blockchain.")

    # Query: "What documents are required for verification?"
    elif "document" in user_input and "required" in user_input:
        return ("Required documents for verification:<br>"
                "&bull; National ID Card or Passport<br>"
                "&bull; Proof of Address (Utility Bill)<br>"
                "Ensure scans are clear to avoid rejection.")

    # Query: "How long does document verification take?"
    elif "how long" in user_input and "verification" in user_input:
        return "Document verification typically takes <b>24 to 48 hours</b> depending on the clarity of the uploaded files and server load."

    # --- TASK: COMPLAINT ASSISTANCE ---

    # Query: "How to file a complaint?"
    elif "file" in user_input and "complaint" in user_input:
        return ("To file a complaint, please describe your issue here directly. "
                "Include the Department Name and a short description. "
                "<br><i>Example: 'Water Department - Pipe leakage in Sector 4'</i>")

    # Logic: Analyze complaint text and predict priority
    # If the user types a long sentence (assumed to be a complaint description)
    elif len(user_input.split()) > 5 and ("leak" in user_input or "bribe" in user_input or "delay" in user_input or "service" in user_input or "bad" in user_input):
        # AI Simulation Logic
        priority = "Medium"
        if "urgent" in user_input or "dangerous" in user_input or "leak" in user_input:
            priority = "High"
        
        return (f"<b>Complaint Registered.</b><br>"
                f"Department: inferred from text.<br>"
                f"<b>AI Priority Analysis: {priority}</b><br>"
                f"Your Complaint ID is #4921. You can track it using this number.")

    # --- TASK: DOCUMENT VERIFICATION GUIDANCE ---
    
    # Query: Guide on uploading / Trust Score explanation
    elif "trust score" in user_input or "score" in user_input:
        return ("<b>Trust Score Meaning:</b><br>"
                "Our AI scans your documents for authenticity.<br>"
                "&bull; <b>90-100%:</b> Verified (Auto-Approved)<br>"
                "&bull; <b>70-89%:</b> Manual Review Required<br>"
                "&bull; <b>Below 70%:</b> Rejected (Re-upload required)")
    
    elif "upload" in user_input:
        return "To upload: Click the 'Upload Documents' button in your profile. Supported formats are PDF, JPG, and PNG. Max size: 5MB."

    # --- GENERAL & FALLBACK ---
    
    elif "hello" in user_input or "hi" in user_input:
        return "Hello! You can ask me about <b>Identity</b>, <b>Documents</b>, or <b>Complaints</b>."

    else:
        return ("I didn't quite understand. You can ask me:<br>"
                "&bull; 'How to file a complaint?'<br>"
                "&bull; 'Check status for ID 12345'<br>"
                "&bull; 'What documents are required?'")

@app.route("/")
def home():
    return render_template_string(html_code)

@app.route("/get_response", methods=["POST"])
def chat():
    user_message = request.form["msg"]
    bot_reply = get_bot_response(user_message)
    return jsonify({"response": bot_reply})

if __name__ == "__main__":
    app.run(debug=True)