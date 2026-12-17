# Batch Unzipper

A lightweight desktop utility that extracts multiple ZIP archives in one go. Each archive is extracted into its own folder, named after the ZIP file, in the same directory as the archive.

## Features

- Select multiple ZIP files or scan one folder for ZIP archives.
- Extract each archive into a separate, automatically named folder.
- Supports `.zip` extensions in upper- or lowercase when scanning a folder.
- Reports successful and failed extractions.
- Checks archive paths to help prevent ZIP path-traversal (Zip Slip) attacks.
- Uses Python's standard library; no third-party packages required.

## Requirements

- Python 3.9 or newer
- Tkinter (included with most standard Python installations; on some Linux distributions it must be installed separately)

## Run

1. Install Python from [python.org](https://www.python.org/downloads/) if it is not already installed.
2. Download or clone this repository.
3. Open a terminal in the project folder.
4. Run:

   ```bash
   python batch_unzipper.py
   ```

5. Choose **Yes** to select a folder containing ZIP files, or **No** to select individual ZIP files.

## Example

If you select:

```text
D:/Downloads/
    invoices.zip
    photos.zip
```

The application creates:

```text
D:/Downloads/
    invoices/
        ...
    photos/
        ...
```

## Notes

- Existing destination folders are reused. Files with matching names may be overwritten by Python's ZIP extraction behavior.
- Folder selection scans only the selected folder, not its subfolders.
- A damaged or unsafe archive is reported as failed; processing continues with the remaining archives.
- Only ZIP archives are supported.

## Run tests

The tests use Python's built-in `unittest` framework:

```bash
python -m unittest discover -s tests -v
```

## Project structure

```text
batch-unzipper/
├── .github/
│   └── workflows/
│       └── tests.yml
├── tests/
│   └── test_batch_unzipper.py
├── .gitignore
├── LICENSE
├── README.md
├── batch_unzipper.py
├── pyproject.toml
└── requirements.txt
```

## License

This project is licensed under the MIT License. See [LICENSE](LICENSE).
