import os
from dotenv import load_dotenv
from services.storage import upload_file_to_blob
from flask import (Flask, redirect, render_template, request, send_from_directory, url_for)

# Load environment variables
load_dotenv()

app = Flask(__name__)

@app.route('/')
def index():
   print('Request for index page received')
   return render_template('index.html')

@app.route('/favicon.ico')
def favicon():
    return send_from_directory(os.path.join(app.root_path, 'static'),
                               'favicon.ico', mimetype='image/vnd.microsoft.icon')

@app.route('/upload', methods=['POST'])
def upload():
   
   file = request.files['file']
   filename = file.filename

   print('File received: %s' % file)

   if file:
       print('Request for upload page received with file=%s' % file)
       upload_file_to_blob(file)
       return render_template('upload.html', filename = filename)
   else:
       print('Request for upload page received with no file or blank file -- redirecting')
       return redirect(url_for('index'))


if __name__ == '__main__':
   app.run(debug=True)
