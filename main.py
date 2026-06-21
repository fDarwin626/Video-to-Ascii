import shutil
import time

import pygame.mixer
from moviepy import VideoFileClip
import cv2
import os

#TODO:(1) Extract audio from video:
#--------THIS FUNCTION EXTRACT AUDIO FROM VIDEO-------#
def extract_audio(video_path, audio_output_path):
    video = VideoFileClip(video_path)
    video.audio.write_audiofile(audio_output_path)
    video.close()

video_path = "video/Test_video.mp4"
audio_output_path = "audio/extracted_audio.mp3"

# let's call our audio extract function with the arguments we gave
# and only extract audio if not already done
if not os.path.exists(audio_output_path):
    extract_audio(video_path, audio_output_path)

#TODO: (2) Open video and read it's property with open cv :
#------THIS FUNCTION LOADS VIDEO AND READ IT PROPERTY AND FRAME RATE PER SECONDS---#
def load_video(video_path):
    cap = cv2.VideoCapture(video_path)
    fps = cap.get(cv2.CAP_PROP_FPS)
    total_frames = int(cap.get(cv2.CAP_PROP_FRAME_COUNT))
    width = int(cap.get(cv2.CAP_PROP_FRAME_WIDTH))
    height = int(cap.get(cv2.CAP_PROP_FRAME_HEIGHT))

    print(f"FPS: {fps}")
    print(f"Total Frames: {total_frames}")
    print(f"Resolution: {width}X{height}")

    return  cap, fps


#TODO: (3) Shrink video frame rate down to fit our terminal:
ASCII_CHARS = ".oO@"
#OTHER ASCII CHARACTERS TO TRY OUT TO JUST UNCOMMENT THE CURRENT ASCII_CHARS
#ASCII_CHARS = " .:-=+*#%@^"
#ASCII_CHARS = " .|/—\\"
#ASCII_CHARS = " ⠁⠃⠇⠿"
#ASCII_CHARS = " ░▒▓█"
#ASCII_CHARS = " ▪▫◾◽■□"


def resize_frame(frame):
    term_width, term_height = shutil.get_terminal_size()
    # Leave one role for safety so the terminal doesn't scroll
    new_width = term_width
    new_height = term_height - 1
    return  cv2.resize(frame, (new_width, new_height))

#TODO: (4) Strip video of it color
def frame_to_grayscale(frame):
    return cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)


# TODO: (5) NOW Map each pixels brightness to a character from ASCII_CHARS ☝🏾
def pixel_to_ascii(frame):
    pixels = frame.flatten()
    ascii_str = "".join(
        [ASCII_CHARS[min(int(pixel) * len (ASCII_CHARS) // 256, len(ASCII_CHARS) - 1)]
         for pixel in pixels]
    )
    return ascii_str

# TODO: (6) CREATE a MASTER function that runs a single frame through all 3 steps
def frame_to_ascii(frame):
    frame = resize_frame(frame)
    frame = frame_to_grayscale(frame)
    ascii_str = pixel_to_ascii(frame)
    frame_width = frame.shape[1]
    ascii_lines = [ascii_str[i: i + frame_width] for i in range
    (0, len(ascii_str), frame_width)]
    return "\n".join(ascii_lines)

# TODO:😁😁😁😁😁 MAIN ENGINE THAT TIES EVERYTHING TOGETHER😁😁😁😁😁🎉🎉::
def play_ascii_animation(video_path, audio_output_path):
    pygame.mixer.init()
    pygame.mixer.music.load(audio_output_path)
    pygame.mixer.music.play()

    cap, fps = load_video(video_path)
    frame_delay = 1 / fps
    start_time = time.time()
    frame_index = 0

    while True:
        ret, frame = cap.read()

        if not ret:
            break

        ascii_frame = frame_to_ascii(frame)
        os.system("cls")
        print(ascii_frame)

        frame_index += 1
        next_frame_time = start_time + (frame_index * frame_delay)
        sleep_time = next_frame_time - time.time()
        if sleep_time > 0:
            time.sleep(sleep_time)


    cap.release()
    while pygame.mixer.music.get_busy():
        time.sleep(0.1)
    pygame.mixer.music.stop()
    pygame.mixer.quit()




play_ascii_animation(video_path, audio_output_path)
