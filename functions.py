from pytubefix import YouTube, Playlist, Channel
from pytubefix.cli import on_progress

def audio_downloader(yt_url):
        yt = YouTube(yt_url, on_progress_callback=on_progress)
        print("Você está baixando apenas o áudio de...")
        print(f"Title: {yt.title}")
        print(f"Author: {yt.author}")
        stream = yt.streams.get_audio_only()
        stream.download(output_path="./downloads")
        print("Download completo!")

def video_downloader(yt_url):
        yt = YouTube(yt_url, on_progress_callback=on_progress)
        print("Você está baixando...")
        print(f"Title: {yt.title}")
        print(f"Author: {yt.author}")
        stream = yt.streams.get_highest_resolution()
        stream.download(output_path="./downloads")
        print("Download completo!")

def playlist_downloader(yt_url):
        pl = Playlist(yt_url)
        print("Você está baixando uma playlist...")
        for video in pl.videos:
            stream = video.streams.get_highest_resolution()
            stream.download(output_path="./downloads")
        print("Download completo!")

def dowload_all_videos_from_channel(yt_url):
        c = Channel(yt_url)
        print("Você está baixando todos os vídeos do canal...")
        print(f"Title: {c.title}")
        print(f"Author: {c.author}")
        for video in c.videos:
            stream = video.streams.get_highest_resolution()
            stream.download(output_path="./downloads")
        print("Download completo!")