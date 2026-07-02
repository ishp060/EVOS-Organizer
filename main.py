from tkinter import Tk, simpledialog, messagebox
from organize_functions import pick_folder, EVOS_organizer


def main():
    root = Tk()
    root.withdraw()

    messagebox.showinfo("EVOS Image Organizer", "Welcome to the EVOS Image Organizer.")

    # Ask how many USB drives using a popup instead of terminal input
    n = simpledialog.askinteger(
        "USB Drives",
        "How many USB drives do you want to scan? Enter 1–4:",
        minvalue=1,
        maxvalue=4
    )

    # If user cancels
    if n is None:
        messagebox.showinfo("EVOS Image Organizer", "Operation cancelled.")
        return

    source_dirs = []

    for i in range(1, n + 1):
        messagebox.showinfo(
            "Select Source Folder",
            f"Select folder for USB drive #{i}."
        )

        path = pick_folder(f"Select USB drive #{i}")

        if not path:
            messagebox.showerror(
                "EVOS Image Organizer",
                f"No folder selected for USB drive #{i}. Operation cancelled."
            )
            return

        source_dirs.append(path)

    messagebox.showinfo(
        "Select Destination Folder",
        "Select destination folder for organized images."
    )

    output_root = pick_folder("Select output folder")

    if not output_root:
        messagebox.showerror(
            "EVOS Image Organizer",
            "No destination folder selected. Operation cancelled."
        )
        return

    try:
        EVOS_organizer(source_dirs, output_root)
        messagebox.showinfo(
            "EVOS Image Organizer",
            "Image organization complete."
        )

    except Exception as e:
        messagebox.showerror(
            "EVOS Image Organizer Error",
            f"An error occurred:\n\n{e}"
        )


if __name__ == "__main__":
    main()