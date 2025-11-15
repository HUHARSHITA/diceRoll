import tkinter as tk
from PIL import Image, ImageTk
import random
import pygame
import time

# 🎧 Initialize pygame mixer
pygame.mixer.init()

# 🎵 Load background music
pygame.mixer.music.load("bg_music.mp3")
pygame.mixer.music.play(-1)  # loop forever

roll_sound = pygame.mixer.Sound("roll.mp3")
sound_on = True

# 🎨 Create window
root = tk.Tk()
root.title("Dice Roller 🎲")
root.geometry("600x600")
root.configure(bg="#823E0B")

# 🎲 Load dice images (scalable)
def load_dice_images(size=220):
    imgs = []
    for i in range(1, 7):
        img = Image.open(f"{i}.png").resize((size, size))
        imgs.append(ImageTk.PhotoImage(img))
    return imgs

dice_images = load_dice_images()

# 🎯 Dice display
dice_label = tk.Label(root, image=dice_images[0], bg="#823E0B", cursor="hand2")
dice_label.pack(pady=100)

# 🎚 Volume control
def toggle_sound():
    global sound_on
    sound_on = not sound_on
    if sound_on:
        volume_btn.config(text="🔊")
        pygame.mixer.music.set_volume(1.0)
    else:
        volume_btn.config(text="🔈")
        pygame.mixer.music.set_volume(0.0)

volume_btn = tk.Button(root, text="🔊", font=("Arial", 16), bg="#823E0B", fg="white",
                       bd=0, activebackground="#823E0B", command=toggle_sound, cursor="hand2")
volume_btn.place(x=550, y=10)

# 🎲 Roll dice function
def roll_dice(event=None):
    if sound_on:
        roll_sound.play()

    for _ in range(20):  # animation frames
        img = random.choice(dice_images)
        dice_label.config(image=img)
        root.update()
        time.sleep(0.04)

    final_num = random.randint(1, 6)
    dice_label.config(image=dice_images[final_num - 1])
    print(f"🎲 You rolled: {final_num}")

# 🔘 Cool Roll Button
roll_btn = tk.Button(root, text="🎲 Roll", font=("Poppins", 18, "bold"),
                     bg="#D9A679", fg="#fff", activebackground="#A66B3D",
                     activeforeground="white", padx=25, pady=10,
                     relief="flat", cursor="hand2", command=roll_dice)
roll_btn.pack(pady=20)

# ✋ Bind clicking on dice
dice_label.bind("<Button-1>", roll_dice)

root.mainloop()
