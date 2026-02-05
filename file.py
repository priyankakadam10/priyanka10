import os
import shutil

Source_Dir = "https://raw.githubusercontent.com/priyankakadam10/repo/main/input"
Destination_Dir = "https://raw.githubusercontent.com/priyankakadam10/repo/main/Output"

os.makedirs(Source_Dir, exist_ok=true)
os.makedirs(Destination_Dir, exist_ok=true)

def trensfer_files():
  for file_name in os.listdir(Source_Dir):
    Source_path = os.path.join(Souce_Dir, file_name)

    if os.path.isfile(Source_path):
      Destination_path = os.path.join(Destination_Dir,file_name)
      shutil.move(Source_path,Destination_path)

if __name__ == "__main__":
  transfer_files()
