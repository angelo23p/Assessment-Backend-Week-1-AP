"""This file defines the API routes."""

# pylint: disable = no-name-in-module

from datetime import datetime, date

from flask import Flask, Response, request, jsonify

from date_functions import (convert_to_datetime, get_day_of_week_on,
                            get_days_between, get_current_age)

app_history = []

app = Flask(__name__)


def add_to_history(current_request):
    """Adds a route to the app history."""
    app_history.append({
        "method": current_request.method,
        "at": datetime.now().strftime("%d/%m/%Y %H:%M"),
        "route": current_request.endpoint
    })

def clear_history():
    """Clears the app history."""
    app_history.clear()


@app.get("/")
def index():
    """Returns an API welcome messsage."""
    return jsonify({"message": "Welcome to the Days API."})

@app.post("/between")
def between():

    data = request.get_json(silent=True)

    if data is None:

        return jsonify({"error": "Missing required data."}), 400

    if "first" not in data or "last" not in data:
        return jsonify({"error": "Missing required data."}), 400

    first = data.get("first")
    last = data.get("last")

    if not isinstance(first, str) or not isinstance(last, str):
        return jsonify({"error":"Unable to convert value to datetime."}), 400

    try:

        first = convert_to_datetime(first)
        last = convert_to_datetime(last)

    except (ValueError, TypeError):
            return jsonify({"error":"Unable to convert value to datetime."}), 400

    if not isinstance(first, datetime) or not isinstance(last, datetime):
        return jsonify({"error": "Unable to convert value to datetime."}), 400

    between_days = get_days_between(first, last)

    add_to_history(request)

    return jsonify({"days":between_days}), 200

@app.post("/weekday")
def weekday():

    data = request.get_json(silent=True)

    if data is None:
    
        return jsonify({"error": "Missing required data."}), 400

    if "date" not in data:
            return jsonify({"error": "Missing required data."}), 400
    
    date = data.get("date")

    if not isinstance(date, str):
        return jsonify({"error":"Unable to convert value to datetime."}), 400

    try:
    
        date = convert_to_datetime(date)

    except ValueError:
        
        return jsonify({"error":"Unable to convert value to datetime."}), 400

    if not isinstance(date, datetime):
            return jsonify({"error": "Unable to convert value to datetime."}), 400

    day_of_the_week = get_day_of_week_on(date)

    add_to_history(request)

    return jsonify({"weekday":day_of_the_week}), 200

@app.get("/current_age")
def current_age():

    birthdate = request.args.get("date")

    if birthdate is None:
        
        return jsonify({"error": "Date parameter is required."}), 400

    try:
        
        birthdate_converted = date.fromisoformat(birthdate)

    except ValueError:

         return jsonify({"error":"Value for date parameter is invalid."}), 400

    ideal_age = get_current_age(birthdate_converted)

    return jsonify({"current_age":ideal_age}), 200

@app.get("/history")
def history():

    try:
        
        number = int(request.args.get("number", "5"))

    except ValueError:
        return jsonify({"error": "Number must be an integer between 1 and 20."}), 400

    if number < 1 or number > 20:
                return jsonify({"error": "Number must be an integer between 1 and 20."}), 400

    history_list = add_to_history(request)

    history_list = app_history[-number:]

    history_list_reversed = history_list[::-1]

    return jsonify(history_list_reversed), 200

@app.delete("/history")
def delete_history():
    clear_history()
    return jsonify({"status": "History cleared"})


if __name__ == "__main__":
    app.config['TESTING'] = True
    app.config['DEBUG'] = True
    app.run(port=8080, debug=True)
