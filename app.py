from flask import Flask, render_template, request, redirect, url_for, send_from_directory, flash
import os
from werkzeug.utils import secure_filename

BASE_DIR = os.path.abspath(os.path.dirname(__file__))
UPLOAD_FOLDER = os.path.join(BASE_DIR, 'uploads')
ALLOWED_EXTENSIONS = {'pdf', 'png', 'jpg', 'jpeg', 'gif', 'txt', 'doc', 'docx', 'xlsx', 'pptx'}

app = Flask(__name__)
app.config['UPLOAD_FOLDER'] = UPLOAD_FOLDER
app.config['MAX_CONTENT_LENGTH'] = 64 * 1024 * 1024
app.secret_key = 'change-me-to-a-secure-random-key'


def allowed_file(filename):
    return '.' in filename and filename.rsplit('.', 1)[1].lower() in ALLOWED_EXTENSIONS


def ensure_upload_folder():
    os.makedirs(app.config['UPLOAD_FOLDER'], exist_ok=True)

# create uploads folder immediately at import/startup to avoid relying on
# `before_first_request` which may not be available in some environments
ensure_upload_folder()


@app.route('/')
def index():
    files = sorted(os.listdir(app.config['UPLOAD_FOLDER']), reverse=True)
    return render_template('index.html', files=files)


@app.route('/upload', methods=['POST'])
def upload():
    if 'file' not in request.files:
        flash('Aucun fichier sélectionné')
        return redirect(url_for('index'))
    file = request.files['file']
    if file.filename == '':
        flash('Aucun fichier sélectionné')
        return redirect(url_for('index'))
    if file and allowed_file(file.filename):
        filename = secure_filename(file.filename)
        dest = os.path.join(app.config['UPLOAD_FOLDER'], filename)
        # avoid overwrite by adding suffix if needed
        base, ext = os.path.splitext(filename)
        i = 1
        while os.path.exists(dest):
            filename = f"{base}({i}){ext}"
            dest = os.path.join(app.config['UPLOAD_FOLDER'], filename)
            i += 1
        file.save(dest)
        flash('Fichier téléchargé avec succès')
    else:
        flash('Type de fichier non autorisé')
    return redirect(url_for('index'))


@app.route('/files')
def files():
    files = sorted(os.listdir(app.config['UPLOAD_FOLDER']), reverse=True)
    return render_template('files.html', files=files)


@app.route('/uploads/<path:filename>')
def uploaded_file(filename):
    return send_from_directory(app.config['UPLOAD_FOLDER'], filename, as_attachment=False)


@app.route('/download/<path:filename>')
def download_file(filename):
    return send_from_directory(app.config['UPLOAD_FOLDER'], filename, as_attachment=True)


if __name__ == '__main__':
    app.run(debug=True)
