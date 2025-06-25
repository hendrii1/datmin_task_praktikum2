from flask import Flask, render_template, request
import numpy as np
import joblib
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

app = Flask(__name__)

# Load the trained model
model = joblib.load('save_model/kmeans_model.pkl')

# Function to create the plot
def create_plot(X, y):
    plt.figure(figsize=(10, 8))
    sns.scatterplot(x=X[:, 0], y=X[:, 1], hue=y, palette="viridis", s=100)
    plt.title("Cluster Visualization")
    plt.xlabel("Annual Income (k$)")
    plt.ylabel("Spending Score (1-100)")
    plt.savefig('static/plot.png')  # Save the plot to static folder
    plt.close()

# Home page route
@app.route('/')
def index():
    return render_template('form.html')

# Predict route
@app.route('/predict', methods=['POST'])
def predict():
    if request.method == 'POST':
        # Retrieve user input from the form
        age = float(request.form['age'])
        annual_income = float(request.form['annual_income'])
        spending_score = float(request.form['spending_score'])
        
        # Perform prediction
        data = np.array([[age, annual_income, spending_score]])
        cluster = model.predict(data)[0]
        
        # Load the original data to create visualizations
        mall_data = pd.read_csv("Mall_Customers.csv")
        X = mall_data.iloc[:, [2, 3, 4]].values
        y = model.predict(X)
        create_plot(X, y)

        # Return the result and plot to the user
        return render_template('result.html', cluster=cluster, image='static/plot.png')

if __name__ == '__main__':
    app.run(debug=True)
