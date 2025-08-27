from flask import Flask, request, jsonify

app = Flask(__name__)

def reformat_array(data):
    
    reformatted_data = {}
    for item in data:
        category = item['category']
        sub_category = item['sub_category']
        if category not in reformatted_data:
            reformatted_data[category] = {}
        if sub_category not in reformatted_data[category]:
            reformatted_data[category][sub_category] = []
        reformatted_data[category][sub_category].append({
            "id": item["id"],
            "name": item["name"]
        })
    return reformatted_data

@app.route('/reformat', methods=['POST'])
def handle_reformat_request():
    try:
        data = request.json
        if not isinstance(data, list):
            return jsonify({"error": "Input must be a list of dictionaries"}), 400
        
        output = reformat_array(data)
        return jsonify(output), 200
    except Exception as e:
        return jsonify({"error": str(e)}), 500

if __name__ == '__main__':
    app.run(debug=True)