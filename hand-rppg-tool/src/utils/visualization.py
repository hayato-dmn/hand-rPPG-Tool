import cv2
import numpy as np

def display_video(frames):
    for frame in frames:
        cv2.imshow('Video', frame)
        if cv2.waitKey(1) & 0xFF == ord('q'):
            break
    cv2.destroyAllWindows()

def plot_rppg_signal(signal):
    import matplotlib.pyplot as plt
    plt.figure(figsize=(10, 4))
    plt.plot(signal)
    plt.title('rPPG Signal')
    plt.xlabel('Time (s)')
    plt.ylabel('Amplitude')
    plt.grid()
    plt.show()