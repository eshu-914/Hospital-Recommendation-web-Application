from flask import Flask, render_template, request, jsonify
import pandas as pd
import os

app = Flask(__name__)
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
csv_path = os.path.join(BASE_DIR, 'mini dataset.csv')
data = pd.read_csv(csv_path)

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/search', methods=['POST'])
def search():
    try:
        medical_condition = request.form['medical_condition']
        budget = float(request.form['budget'])
        
        # Debugging output
        print(f"Received Medical Condition: '{medical_condition}', Budget: {budget}")
        
        # Check the columns in the dataset
        print("Dataset Columns:", data.columns.tolist())
        
        # Filtering the data based on medical condition (case insensitive)
        filtered_data = data[data['Medical Condition'].str.lower() == medical_condition.lower()]
        
        # Filter out invalid billing amounts and NaN ratings
        filtered_data = filtered_data[filtered_data['Billing Amount'] > 0]  # Keep only positive billing amounts
        filtered_data = filtered_data[filtered_data['Rating'].notna()]  # Remove entries with NaN ratings

        # Further filter based on budget
        filtered_data = filtered_data[filtered_data['Billing Amount'] <= budget]

        # Check if any results were found
        if filtered_data.empty:
            return jsonify({'error': 'No hospitals found within the specified budget.'})

        # Prepare the result data
        result_data = filtered_data[['Hospital', 'Insurance Provider', 'Billing Amount', 'Medication', 'Rating']].to_dict(orient='records')
        
        # Send back the result
        return jsonify(result_data)

    except Exception as e:
        print(f"Error: {str(e)}")  # Print the error to console for debugging
        return jsonify({'error': f"An error occurred: {str(e)}"})


if __name__ == '__main__':
    app.run(debug=True)
