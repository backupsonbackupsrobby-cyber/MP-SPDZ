import json
import os
import requests

def compute_monolith_intent():
    print("🧠 Python Engine: Analyzing full C-Drive geometric matrix against Ollama...")
    
    OLLAMA_URL = "http://localhost:11434/api/generate"
    MODEL = "llama3.2:1b"
    
    matrix_path = r"C:\Monolith\03_data\c_drive_matrix.json"
    output_path = r"C:\Monolith\04_output\gta1111_execution.json"
    
    # Ingest matrix safely, bypassing hidden Windows BOM signatures
    with open(matrix_path, "r", encoding="utf-8-sig") as f:
        matrix_data = json.load(f)
        
    total_channels = len(matrix_data.get("c_drive_matrix", []))
    print(f"🔒 Locked Key: {matrix_data.get('alignment_key')} | Total Mapped Channels: {total_channels}")
    
    # Package intent directly for the local model endpoint
    payload = {
        "model": MODEL,
        "prompt": f"You are the Monolith System Core. The C-Drive has been mapped across {total_channels} channels onto the 3600 baseline. Provide a valid PowerShell 5.1 command snippet to verify the structural integrity of these root files. Return ONLY the raw code inside a JSON key named 'cmd'.",
        "stream": False,
        "format": "json",
        "options": {
            "temperature": 0.0,
            "num_ctx": 4096,
            "num_predict": 256
        }
    }
    
    try:
        response = requests.post(OLLAMA_URL, json=payload, timeout=60)
        raw_out = response.json().get('response', '{}')
        cmd_out = json.loads(raw_out).get("cmd", "")
        
        # FIXED: Cleared the blank key syntax error here
        final_payload = {
            "status": "COHERENT",
            "alignment_key": "GTA1111",
            "total_channels": total_channels,
            "generated_system_directive": cmd_out
        }
        with open(output_path, "w", encoding="utf-8") as f:
            json.dump(final_payload, f, indent=4)
            
        print("\n🚀 [Monolith Full-Drive Execution State]:")
        print(f"   Directive: {cmd_out}")
        print(f"✅ Success! Monolith aligned and saved cleanly to 04_output.")
    except Exception as e:
        print(f"❌ Monolith Intent Fault: {e}")

if __name__ == "__main__":
    compute_monolith_intent()
