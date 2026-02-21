from functions import audio_downloader, video_downloader, playlist_downloader, dowload_all_videos_from_channel

def main():
    print("Bem-vindo ao YouTube Downloader!")
    yt_url = input("Por favor insira a URL: ")
    print("Agora escolha uma opção:")
    print("1. Baixar apenas o áudio")
    print("2. Baixar o vídeo")
    print("3. Baixar uma playlist")
    print("4. Baixar todos os vídeos de um canal")

    choice = input("Digite o número da opção desejada: ")

    if choice == "1":
        audio_downloader(yt_url)
    elif choice == "2":
        video_downloader(yt_url)
    elif choice == "3":
        playlist_downloader(yt_url)
    elif choice == "4":
        dowload_all_videos_from_channel(yt_url)
    else:
        print("Opção inválida. Por favor, escolha uma opção válida.")


if __name__ == "__main__":
    main()