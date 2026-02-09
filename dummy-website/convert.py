import os
import subprocess
import random
os.listdir('static')

target_file = random.choice(os.listdir('my_movie_folder'))
subprocess.run(['ffmpeg', '-i', input_file, '-codec','copy', output_file])