"""Batch Unzipper: extract multiple ZIP archives into separate folders."""

from pathlib import Path
import zipfile
import tkinter as tk
from tkinter import filedialog, messagebox


def _is_safe_member(destination: Path, member_name: str) -> bool:
    """Return False if a ZIP member would extract outside destination."""
    target = (destination / member_name).resolve()
    root = destination.resolve()
    try:
        target.relative_to(root)
        return True
    except ValueError:
        return False


def unzip_files(zip_files):
    """Extract each ZIP file into a sibling folder named after the archive.

    Returns a list of (archive_path, status_message) results.
    """
    results = []

    for zip_file in zip_files:
        archive = Path(zip_file)
        destination = archive.parent / archive.stem

        try:
            if not zipfile.is_zipfile(archive):
                raise zipfile.BadZipFile("The selected file is not a valid ZIP archive.")

            with zipfile.ZipFile(archive, "r") as zip_ref:
                unsafe_members = [
                    member for member in zip_ref.namelist()
                    if not _is_safe_member(destination, member)
                ]
                if unsafe_members:
                    raise ValueError("Archive contains an unsafe file path.")

                destination.mkdir(parents=True, exist_ok=True)
                zip_ref.extractall(destination)

            results.append((str(archive), f"Extracted to: {destination}"))
        except (OSError, zipfile.BadZipFile, zipfile.LargeZipFile, RuntimeError, ValueError) as exc:
            results.append((str(archive), f"Failed: {exc}"))

    return results


def main():
    root = tk.Tk()
    root.withdraw()

    choose_folder = messagebox.askyesno(
        "Unzip Mode",
        "Select a folder containing ZIP files?\n\n"
        "Yes: choose a folder\nNo: choose individual ZIP files"
    )

    if choose_folder:
        folder = filedialog.askdirectory(title="Select Folder Containing ZIP Files")
        if not folder:
            return
        zip_files = sorted(
            str(path) for path in Path(folder).iterdir()
            if path.is_file() and path.suffix.lower() == ".zip"
        )
    else:
        zip_files = filedialog.askopenfilenames(
            title="Select ZIP Files",
            filetypes=[("ZIP files", "*.zip"), ("All files", "*.*")]
        )

    if not zip_files:
        messagebox.showinfo("Batch Unzipper", "No ZIP files were selected or found.")
        return

    results = unzip_files(zip_files)
    succeeded = sum(message.startswith("Extracted to:") for _, message in results)
    failed = len(results) - succeeded

    summary = [
        f"{'SUCCESS' if message.startswith('Extracted to:') else 'FAILED'}: {archive}\n{message}"
        for archive, message in results
    ]
    report = (
        f"Completed: {succeeded} successful, {failed} failed.\n\n"
        + "\n\n".join(summary)
    )

    print(report)
    if failed:
        messagebox.showwarning("Batch Unzipper - Completed with Errors", report)
    else:
        messagebox.showinfo("Batch Unzipper - Complete", report)


if __name__ == "__main__":
    main()
