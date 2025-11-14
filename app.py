
from flask import Flask, render_template, url_for, request, redirect, send_from_directory, flash
from werkzeug.utils import secure_filename
import urllib.request
from gtts import gTTS
from docx import Document
import os
import aspose.words as aw
from robot_speak import robot_speak
from robot_speak_v2 import robot_speak_v2
from img_to_string import img_to_string

UPLOAD_FOLDER = 'static/uploads/'
ALLOWED_EXTENSIONS = set(['png', 'jpg', 'jpeg', 'gif'])
text = ""

app = Flask(__name__, template_folder='template')
app.config["SECRET_KEY"] = 'quang_huy_qua_dep_trai'
app.config['UPLOAD_FOLDER'] = UPLOAD_FOLDER
app.config['MAX_CONTENT_LENGTH'] = 16 * 1024 * 1024


def allowed_file(filename):
    return '.' in filename and filename.rsplit('.', 1)[1].lower() in ALLOWED_EXTENSIONS


def img_to_str(files):
    content = ""
    for file in files:
        file_path = './static/uploads/'+ file
        text = img_to_string(img_path=file_path)
        content += text
    text = content
    return content        


def dlt_img():
    for file in os.listdir('./static/uploads/'):
        filename = './static/uploads/'+file
        os.remove(filename)


@app.route('/')
def upload_form():
    return render_template('homepage.html')


@app.route('/', methods=['POST'])
def upload_image():
    file_names = []
    path = './static/uploads/'
    file_audio = './static/audio/sound.mp3'
    
    if 'files[]' not in request.files:
        flash('No file part')
        return redirect(request.url)
    files = request.files.getlist('files[]')
    if os.listdir(path) != 0 and os.listdir('./static/audio/') != 0:
        dlt_img()
        os.remove(file_audio)
        for file in files:
            if file and allowed_file(file.filename):        
                filename = secure_filename(file.filename)
                file_names.append(filename) 
                file.save(os.path.join(app.config['UPLOAD_FOLDER'], filename))
            else:
                flash('Bạn chỉ có thể tải lên hình ảnh có định dạng như -> png, jpg, jpeg, gif')
                return redirect(request.url)
    content = img_to_str(files=file_names)
    global text
    text = content
    robot_speak(content, True)
    print(content)
    return render_template('homepage.html', filenames=file_names, file_audio=file_audio, content=content)


@app.route('/display/<filename>')
def display_image(filename):
    return redirect(url_for('static', filename='uploads/'+filename), code=301)


# lưu ra file text
@app.route('/export', methods=['GET', 'POST'])
def export_to_word():
    global text
    if request.method == 'POST' and 'export' in request.form:
        document = Document()
        document.add_paragraph(text=text)
        document.save('C:/Users/USER/Desktop/fileOut.docx')
    return redirect(url_for('upload_image'))
    # return redirect('/')

if __name__ == "__main__":
    app.run(debug=True)
    
    
