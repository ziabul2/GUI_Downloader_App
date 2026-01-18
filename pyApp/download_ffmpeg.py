import os
import sys
import zipfile
import shutil
import urllib.request
import ssl

def download_ffmpeg():
    print("Downloading FFmpeg...")
    url = "https://www.gyan.dev/ffmpeg/builds/ffmpeg-release-essentials.zip"
    zip_path = "ffmpeg.zip"
    
    # Bypass SSL verification if needed (sometimes needed on restrictive systems)
    ctx = ssl.create_default_context()
    ctx.check_hostname = False
    ctx.verify_mode = ssl.CERT_NONE
    
    try:
        with urllib.request.urlopen(url, context=ctx) as response, open(zip_path, 'wb') as out_file:
            shutil.copyfileobj(response, out_file)
    except Exception as e:
        print(f"Error downloading FFmpeg: {e}")
        return False

    print("Extracting FFmpeg...")
    try:
        with zipfile.ZipFile(zip_path, 'r') as zip_ref:
            # Find the bin folder in the zip
            bin_path = None
            for file in zip_ref.namelist():
                if file.endswith('bin/ffmpeg.exe'):
                    bin_path = os.path.dirname(file)
                    break
            
            if not bin_path:
                print("Could not find bin folder in zip")
                return False
                
            # Extract ffmpeg.exe and ffprobe.exe
            for exe in ['ffmpeg.exe', 'ffprobe.exe']:
                source = f"{bin_path}/{exe}"
                target = exe
                print(f"Extracting {exe}...")
                with zip_ref.open(source) as source_file, open(target, 'wb') as target_file:
                    shutil.copyfileobj(source_file, target_file)
                    
    except Exception as e:
        print(f"Error extracting FFmpeg: {e}")
        return False
    finally:
        if os.path.exists(zip_path):
            os.remove(zip_path)
            
    print("FFmpeg downloaded and extracted successfully!")
    return True

if __name__ == "__main__":
    if not (os.path.exists("ffmpeg.exe") and os.path.exists("ffprobe.exe")):
        download_ffmpeg()
    else:
        print("FFmpeg already present.")
