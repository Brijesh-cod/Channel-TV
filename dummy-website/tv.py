from flask import Flask,render_template,make_response,request
import os
import random


tv = Flask(__name__)


# defining the channels and where their files are

CHANNELS = {
    "1": "movies",
    "2": "cartoons",
    "3": "drama"
}
AD_FOLDER = "ads"

@tv.route('/')
@tv.route('/channel/<id>')


def home(id="1"):

    # 1. determine which folder to look in

    folder_name = CHANNELS.get(id,"cartoons")
    video_dir = os.path.join('static',folder_name)
    ad_dir = os.path.join('static', AD_FOLDER)

    # 2. chance to play an AD
    is_ad = random.random() < 0.20

    


    if not videos:
        return "No videos found in this category!"

    selected = random.choice(videos)
    
    response = make_response(render_template("tv.html", 
                                             video_file=selected, 
                                             current_channel=id,
                                             channel_type=now_playing_type))
    
    # Force refresh headers
    response.headers['Cache-Control'] = 'no-cache, no-store, must-revalidate'
    return response

# i wrote this
# def home(id='2'): 

    # folder_name = CHANNELS.get(id,"cartoons")
    # videos = [ v for v in os.listdir('static/cartoon') if v.lower().endswith('.mp4')]
    # 


                                                                                                # @tv.route('/channels/<id>')
                                                                                                # def channels(id):
                                                                                                #     channels = {
                                                                                                #         "1":"movies",
                                                                                                #         "2":"cartoons",
                                                                                                #         "3":"drama"
                                                                                                #     }
                                                                                                # ads_folder = "ads"
    


# def home(): 
#     videos = None

#     def channel(channels):
#         # videos = None         #this is to initializing the variable to giving it a null value

#         match channels:
#             case 1:
#                 videos = [v for v in os.listdir('static/movies') if v.lower().endswith('.mp4')]
#                 return videos
        



    # get the list of videos
# videos = [ v for v in  os.listdir('static') if v.lower().endswith('.mp4')]
    


    # # safety check 
    # if not videos:
    #     return "no videos found"
                                                                                                                                    # THIS CODE IS TO RANDOMISE THE OUTPUT VIDEOS ON THE WEBPAGE
                                                                                                                                    # # pick a random video
                                                                                                                                    # selected = random.choice(videos)
    
    # force the browser NOT to cache the page
    response = make_response(render_template("tv.html",video_file=videos))
    response.headers['Cache-Control'] = 'no-cache, no-store, must-revalidate'
    response.headers['Pragma'] = 'no-cache'
    return response

    # return render_template("tv.html",video_file=selected)
    

if __name__ == "__main__":
    tv.run(debug=True)