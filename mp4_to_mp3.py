import os
import subprocess

files = os.listdir("videos")
for file in files:
    if not os.path.exists("audios"):
        os.mkdir("audios")
    name = file.replace(".mp4","").replace("_", " ")
    file_name = name.split(" Sigma")[0]
    file_number = name.split(" Tutorial ")[1].split(" ")[0]
    subprocess.run(["ffmpeg", "-i", f"videos/{file}", f"audios/{file_number}_{file_name}.mp3"])
    print(f"{file_number}_{file_name}")