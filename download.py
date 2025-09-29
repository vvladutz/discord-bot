import yt_dlp
import os 

def download_mp3(link):
    filename = "temp"
    options = {
        'format': 'bestaudio/best',
        'outtmpl': f'{filename}.%(ext)s',
        'postprocessors': [{
            'key': 'FFmpegExtractAudio',
            'preferredcodec': 'mp3',
            'preferredquality': '192',
        }],
    }
    
    with yt_dlp.YoutubeDL(options) as ydl:
        ydl.download([link])
    
    return 
        

def delete_temp():
    os.remove("temp.mp3")
    return