from django.shortcuts import render
import numpy as np
import pickle
import os

# Load model
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
model = pickle.load(open(os.path.join(BASE_DIR, 'model.pkl'), 'rb'))

def home(request):
    return render(request, 'home.html')

def predict(request):
    if request.method == 'POST':
        N = float(request.POST['N'])
        P = float(request.POST['P'])
        K = float(request.POST['K'])
        temp = float(request.POST['temp'])
        humidity = float(request.POST['humidity'])
        ph = float(request.POST['ph'])
        rainfall = float(request.POST['rainfall'])

        data = np.array([[N, P, K, temp, humidity, ph, rainfall]])
        result = model.predict(data)[0]

        return render(request, 'result.html', {'result': result})