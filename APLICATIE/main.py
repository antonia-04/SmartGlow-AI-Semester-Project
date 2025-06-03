from flask import Flask, Response, jsonify, render_template, request
from flask_cors import CORS
import io
#from tensorflow.keras.preprocessing import image
#from ai_project_2 import model

app = Flask(__name__)
CORS(app)

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/photo', methods=['POST'])
def load_photo():
    file = request.files['photo']
    print('file: ',file)
    # try:
    #     # Step 1: Read image as bytes and open it using PIL
    #     img = image.load_img(io.BytesIO(file.read()), target_size=(150, 150))

    #     # Step 2: Convert to array and normalize
    #     img_array = image.img_to_array(img) / 255.0

    #     # Step 3: Reshape for model input
    #     img_array = img_array.reshape((1, 150, 150, 3))

    #     # Step 4: (Optional) Predict using your model
    #     #result = model.predict(img_array)
    #     #message = 'Wrinkles detected' if result[0][0] > 0.5 else 'No wrinkles found'
    #     message = 'Image processed successfully'
    #     return jsonify({'message': message}), 201
    # except Exception as e:
    #     return jsonify({'error': str(e)}), 500


if __name__ == '__main__':
    app.run(debug=False,port=5501)

