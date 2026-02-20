from pytubefix import YouTube
from pytubefix.cli import on_progress

yt_url = input("Insira a URL: ")

# Condiciona baixar audio ou vídeo
option = input("Deseja baixar o áudio ou o vídeo? (a/v): ").lower()
if option == "a":
    yt = YouTube(yt_url, on_progress_callback=on_progress)
    print("Você está baixando apenas o áudio de...")
    print(f"Title: {yt.title}")
    print(f"Author: {yt.author}")

    stream = yt.streams.get_audio_only()
    stream.download(output_path="./downloads")

elif option == "v":
    yt = YouTube(yt_url, on_progress_callback=on_progress)
    print("Você está baixando...")
    print(f"Title: {yt.title}")
    print(f"Author: {yt.author}")

    stream = yt.streams.get_highest_resolution()
    stream.download(output_path="./downloads")

print("Download completed!")

if __name__ == "__main__":
    pass