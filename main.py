import tkinter as tk
from KM_app import KMWorkoutApp


def main():
    root = tk.Tk()
    app = KMWorkoutApp(root)
    root.mainloop()


if __name__ == "__main__":
    main()
