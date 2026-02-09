from flask import Flask, render_template, request
import os
import random
import time

app = Flask(__name__)

# Channel configuration
CHANNELS = {
    "1": {"name": "Movies", "folder": "movies"},
    "2": {"name": "Cartoons", "folder": "cartoons"}, 
    "3": {"name": "Drama", "folder": "drama"}
}

def get_videos(folder_name):
    """Get all videos from a channel folder"""
    folder_path = os.path.join('static', folder_name)
    if not os.path.exists(folder_path):
        return []
    return [v for v in os.listdir(folder_path) if v.endswith('.mp4')]

def get_channel_program(channel_id):
    """Get current program for a channel"""
    channel = CHANNELS.get(channel_id, CHANNELS["1"])
    videos = get_videos(channel["folder"])
    
    if not videos:
        return None, f"No videos in {channel['name']}"
    
    # Simple: pick random video
    current_video = random.choice(videos)
    return current_video, None

@app.route('/')
def index():
    """Channel selection page"""
    return render_template('channels.html', channels=CHANNELS)

@app.route('/channel/<channel_id>')
def channel(channel_id):
    """Watch a specific channel"""
    video, error = get_channel_program(channel_id)
    
    if error:
        return error
    
    channel_name = CHANNELS[channel_id]["name"]
    return render_template('watch.html', 
                         video_file=video,
                         channel_name=channel_name,
                         channel_id=channel_id)

if __name__ == "__main__":
    app.run(debug=True)