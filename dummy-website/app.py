from flask import Flask, render_template, request, redirect, url_for
import os, random, time, subprocess
from werkzeug.utils import secure_filename # Added this for safe filenames

app = Flask(__name__)

# Make sure the static folder exists so it doesn't crash on startup
if not os.path.exists('static'):
    os.makedirs('static')

@app.route('/')
def index():
    # Filter for mp4 files
    videos = [v for v in os.listdir('static') if v.endswith('.mp4')]
    
    if not videos:
        return "<h1>No videos found!</h1><p>Please upload an MP4 or MKV file to the 'static' folder.</p>"
    
    selected = random.choice(videos)
    # Calculate sync time
    calculated_seconds = time.time() % 86400
    
    return render_template('index.html', 
                           video_file=selected, 
                           start_time=calculated_seconds, 
                           all_videos=videos)

@app.route('/upload', methods=['POST'])
def handle_upload():
    if 'my_video' not in request.files:
        return redirect(url_for('index'))
        
    file = request.files['my_video']
    
    if file and file.filename != '':
        # secure_filename turns "My Movie ~1.mp4" into "My_Movie_1.mp4"
        filename = secure_filename(file.filename)
        filepath = os.path.join('static', filename)
        file.save(filepath)
        
        # If it's an MKV, convert it to MP4 so the browser can play it
        if filename.lower().endswith('.mkv'):
            output_path = filepath.rsplit('.', 1)[0] + ".mp4"
            # This runs FFmpeg to convert the file
            subprocess.run(['ffmpeg', '-i', filepath, '-codec', 'copy', output_path])
            
    return redirect(url_for('index'))

if __name__ == "__main__":
    app.run(debug=True)