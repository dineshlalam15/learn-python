from threading import Thread
from time import sleep

def download(file_name):
    print("Downloading file... ", file_name)
    sleep(0.5)
    print("Download Complete")

if __name__ == '__main__':
    files = ['video.mp4', 'image.png', 'data.csv']
    for f in files: 
        download(f)
    print("Bye")