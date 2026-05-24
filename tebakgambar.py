import sounddevice as sd
import numpy as np
import threading
import tkinter as tk
from tkinter import messagebox
from PIL import Image, ImageTk
import os
import random
import speech_recognition as sr

# ----------------------------------------------
# 1. CLASS BASE GAME
# ----------------------------------------------
class Game:
    def __init__(self, root):
        self.root = root
        self.grade = 0 
        self.tema = None  
        self.tema_game = None

    def apply_background(self, window):
        try:
            bg_image = Image.open("e9465348ee3b6da30f2ad00d7cd5e1fd.jpg")  
            bg_photo = ImageTk.PhotoImage(bg_image.resize((800, 500), Image.Resampling.LANCZOS))
            bg_label = tk.Label(window, image=bg_photo)
            bg_label.place(relwidth=1, relheight=1)
            bg_label.image = bg_photo
        except Exception as e:
            print(f"Background image not found or error: {e}")

    def center_window(self, window, width, height):
        lebar_layar = window.winfo_screenwidth()
        tinggi_layar = window.winfo_screenheight()

        x = (lebar_layar // 2) - (width // 2)
        y = (tinggi_layar // 2) - (height // 2)

        window.geometry(f"{width}x{height}+{x}+{y}")

    def close_previous_windows(self):
        if self.tema:
            self.tema.destroy()
        if self.tema_game:
            self.tema_game.destroy()

# ----------------------------------------------
# 2. CLASS TEBAK GAMBAR
# ----------------------------------------------
class TebakGambarApp(Game):  # Inheritance TebakGambarApp mewarisi kelas Game
    def __init__(self, root):
        super().__init__(root)  # Memanggil konstruktor superclass Game
        self.root.title("Main Menu")
        self.root.geometry("800x500")
        self.root.resizable(False, False)

        # Ganti background warna
        self.apply_background(self.root)

        # Label Selamat Datang
        self.label = tk.Label(text="Selamat datang di Aplikasi Tebak Gambar!", font=("Montserrat", 16), bg="#A2C4F1")
        self.label.place(x=199, y=80)  

        # Tombol Mulai Game
        self.start_button = tk.Button(
            text="Mulai Game", width=20, height=2, command=self.open_tema,
            bg="#FFD700", activebackground="#7BD88A", relief="raised", bd=8, font=("Montserrat", 12)
        )
        self.start_button.place(x=300, y=200)  

        # Tombol Keluar
        self.exit_button = tk.Button(
            text="Keluar", width=20, height=2, command=self.exit_app,
            bg="#FFD700", activebackground="#7BD88A", relief="raised", bd=8, font=("Montserrat", 12)
        )
        self.exit_button.place(x=300, y=300)

        self.tema = None
        self.tema_game = None

    def open_tema(self):
        self.root.withdraw()
        self.close_previous_windows() 

        self.tema = tk.Toplevel(self.root)
        self.tema.title("Pilih Tema")
        self.tema.geometry("800x500")
        self.tema.resizable(False, False)

        # Terapkan background
        self.apply_background(self.tema)

        self.center_window(self.tema, 800, 500)

        try:
            kanan_img_raw = Image.open("ff2099b1c76fcc6abd2c1f77c3e1bc91 (1).jpg")
            kanan_img_resized = kanan_img_raw.resize((150, 150))
            kanan_img = ImageTk.PhotoImage(kanan_img_resized)

            kiri_img_raw = Image.open("hewan.jpg")
            kiri_img_resized = kiri_img_raw.resize((150, 150))
            kiri_img = ImageTk.PhotoImage(kiri_img_resized)
        except Exception as e:
            print(f"Error: {e}")
            kanan_img = kiri_img = ImageTk.PhotoImage(Image.new("RGB", (150, 150), color="gray"))

        # Komponen kiri (Binatang)
        kiri_label = tk.Label(self.tema, image=kiri_img, bg="#A2C4F1")
        kiri_label.image = kiri_img
        kiri_label.place(x=200, y=70) 

        kiri_button = tk.Button(self.tema, text="Binatang", command=lambda: self.start_specific_game("kiri"),
                                bg="#FF7F50", activebackground="#7BD88A", relief="raised", bd=7,
                                font=("Montserrat", 9))
        kiri_button.place(x=230, y=250)

        # Komponen kanan (Tumbuhan)
        kanan_label = tk.Label(self.tema, image=kanan_img, bg="#A2C4F1")
        kanan_label.image = kanan_img
        kanan_label.place(x=450, y=70)

        kanan_button = tk.Button(self.tema, text="Tumbuhan", command=lambda: self.start_specific_game("kanan"),
                                bg="#FF7F50", activebackground="#7BD88A", relief="raised", bd=7,
                                font=("Montserrat", 9))
        kanan_button.place(x=480, y=250)

        # Tombol kembali ke menu utama
        back_button = tk.Button(self.tema, text="Kembali ke Menu Utama", command=self.back_to_menu,
                                bg="#FFD700", activebackground="#7BD88A", relief="raised", bd=8,
                                font=("Montserrat", 10))
        back_button.place(x=300, y=400)

    # ------------------------------------------------
    # POLIMORFISME (Overriding Method)
    # ------------------------------------------------
    def start_specific_game(self, option):
        self.close_previous_windows()
        if option == "kanan":
            folder_path = "Tumbuhan/"
        elif option == "kiri":
            folder_path = "Binatang/"
        else:
            messagebox.showinfo("Error", "Tema tidak dikenal!")
            return

        try:
            gambar_files = sorted(os.listdir(folder_path))
            gambar_files = [file for file in gambar_files if file.lower().endswith(('png', 'jpg', 'gif'))]

            if gambar_files:
                random.shuffle(gambar_files)
                self.gambar_files_rest = gambar_files
                self.tema_game = tk.Toplevel(self.root)
                self.tema_game.title(f"Tema {option.capitalize()}")
                self.tema_game.geometry("800x500")

                # Terapkan background
                self.apply_background(self.tema_game)

                self.center_window(self.tema_game, 800, 500)

                self.current_image_idx = 0
                self.label = tk.Label(self.tema_game)
                self.label.pack(expand=True)

                self.number_label = tk.Label(self.tema_game, text="Gambar 1", font=("Helvetica", 16), bg=("#A2C4F1"))
                self.number_label.place(x=350, y=30)

                # Tombol untuk memulai pengenalan suara
                self.voice_button = tk.Button(self.tema_game, text="Jawab dengan Suara", 
                              command=lambda: self.voice_input(self.tema_game, folder_path),
                              bg="#FFD700", activebackground="#7BD88A", relief="raised", bd=8, font=("Montserrat", 10))
                self.voice_button.place(x=325, y=425)

                self.change_image(self.tema_game, folder_path)
            else:
                messagebox.showinfo("Info", "Tidak ada gambar di folder tersebut!")
        except Exception as e:
            print(f"Error: {e}")
            messagebox.showerror("Error", "Terjadi kesalahan saat memuat gambar.")

    def change_image(self, tema, folder_path):
        if self.current_image_idx < min(10, len(self.gambar_files_rest)):  # Membatasi hanya 10 gambar
            image_path = os.path.join(folder_path, self.gambar_files_rest[self.current_image_idx])
            self.display_image(tema, image_path)

            # Update nomor gambar sesuai urutan
            self.number_label.config(text=f"Gambar {self.current_image_idx + 1}")

            self.current_image_idx += 1
        else:
            self.show_final_score(tema)

    def display_image(self, tema, image_path):
        try:
            img = Image.open(image_path)
            img_resized = img.resize((300, 300), Image.Resampling.LANCZOS)
            img_tk = ImageTk.PhotoImage(img_resized)
            self.label.config(image=img_tk)
            self.label.image = img_tk
        except Exception as e:
            print(f"Error: {e}")

    def voice_input(self, tema, folder_path):
        self.voice_button.config(state=tk.DISABLED)

        recognizer = sr.Recognizer()

        def listen_and_recognize():
            with sr.Microphone() as source:
                recognizer.adjust_for_ambient_noise(source)
                print("Silakan berbicara...")
                try:
                    audio = recognizer.listen(source, timeout=5) 
                    print("Mengenali suara...")
                    command = recognizer.recognize_google(audio, language="id-ID")
                    print(f"Anda berkata: {command}")

                    current_image_name = self.gambar_files_rest[self.current_image_idx - 1].split('.')[0]
                    if command.lower() == current_image_name.lower():
                        self.grade += 1
                        print(f"Anda Benar!")
                        messagebox.showinfo("Hasil", "Anda Benar!")
                    else:
                        print("Anda Salah")
                        messagebox.showinfo("Hasil", f"Anda Salah! Jawaban yang benar: {current_image_name}")

                except sr.WaitTimeoutError:
                    print("Tidak ada suara yang terdeteksi.")
                    messagebox.showinfo("Error", "Tidak ada suara yang terdeteksi.")
                    self.voice_button.config(state=tk.NORMAL)
                    return
                except Exception as e:
                    print(f"Error: {e}")
                    messagebox.showerror("Error", "Kesalahan saat mengenali suara.")
                    self.voice_button.config(state=tk.NORMAL)
                    return

            self.voice_button.config(state=tk.NORMAL)

            self.change_image(tema, folder_path)

        threading.Thread(target=listen_and_recognize).start()

    def show_final_score(self, tema):
        score_window = tk.Toplevel(self.root)
        score_window.title("Hasil Akhir")
        score_window.geometry("400x300")

        self.apply_background(score_window)

        self.center_window(score_window, 400, 300)

        score_akhir = self.grade * 2
        score_label = tk.Label(score_window, text=f"Grade Anda: {score_akhir} / 20", font=("Helvetica", 16),bg="#A2C4F1")
        score_label.pack(expand=True)

        back_button = tk.Button(score_window, text="Kembali ke Menu Utama", command=self.back_to_menu,
                                bg="#FFD700", activebackground="#7BD88A", relief="raised", bd=5)
        back_button.pack(pady=10, expand=True)

    def back_to_menu(self):
        self.grade = 0
        self.close_previous_windows()
        self.root.deiconify()

    def exit_app(self):
        self.root.quit()

# ----------------------------------------------
# 4. MAIN PROGRAM EXECUTION
# ----------------------------------------------
if __name__ == "__main__":
    root = tk.Tk()
    game_app = TebakGambarApp(root)
    root.mainloop()