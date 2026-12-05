
import tkinter as tk

from backend.tasks import setup_database
from frontend.app import STSMSApp


def main():
    setup_database()

    root = tk.Tk()
    app = STSMSApp(root)

    root.mainloop()


if __name__ == "__main__":
    main()
