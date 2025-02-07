# Vector-Glyph (vig)
CLI (command line utility) 


# Vig - Your Minimalist CLI Text Editor

Vig is a simple, command-line text editor built in Python. It provides basic file creation, reading, editing, and listing capabilities, all within your terminal.  It's designed to be lightweight and easy to use, with no external dependencies (after building the executable).

## Features

*   **Create:** Create new text files.
*   **Read:** View the contents of text files with line numbers.
*   **Edit:** Modify existing text files using a line-by-line editor with arrow key navigation, backspace, and Enter key support.
*   **List:** List available text files in the current directory (or a specified directory).
*   **Change Directory (cd):** Navigate between directories within the editor.
*    **Cross Platform** Works in Linux, MacOS and Windows

## Installation

FIRST WAY:
   YOu can just download the Vig.exe




SECOND WAY:

1.  **Prerequisites:** You need Python 3 installed on your system.
2.  **Download:** Clone this repository or download the `Vig.py` file.
3.  **Build Executable (Recommended):**

    *   Install PyInstaller:
        ```bash
        pip install pyinstaller
        ```


    *   Build the executable:
        ```bash
        1. pyinstaller --onefile Vig.py
        2. open Vig (an exe file)
        ```
        This will create a standalone executable (`Vig.exe` on Windows, `Vig` on Linux/macOS) in the `dist` folder. The `--onefile` option creates a single file, and `--hidden-import msvcrt` is often needed on Windows to ensure proper keyboard input handling.

3.  **Run:**
    *   **Executable (Recommended):**  Navigate to the `dist` folder in your terminal and run the executable (e.g., `./Vig` on Linux/macOS, `Vig.exe` on Windows). You can also copy the executable to a different location.
    *    **From Source** `python Vig.py`

## Usage

Once you run Vig, you'll be presented with a `>` prompt.  Here are the available commands:

*   **`create <filename>`:** Creates a new text file.  If you don't include the `.txt` extension, it will be added automatically.  Example: `create myfile` (creates `myfile.txt`).
*   **`read <filename>`:** Reads and displays the contents of a text file, including line numbers. Example: `read myfile`.
*   **`edit <filename>`:** Opens a text file for editing.
    *   You'll be prompted to enter the line number you want to edit, or enter 'new' to append to the end of the file.
    *   Use the arrow keys to move the cursor within the line.
    *   Use Backspace to delete characters.
    *   Press Enter to *confirm the changes to the current line*.
    *   Press ESC to save and exit the editor.
*   **`list`:** Lists all `.txt` files in the current directory.
*   **`cd <directory>`:** Changes the current working directory.  Example: `cd documents` (changes to the "documents" subdirectory). You can use `cd ..` to go up one level.
*   **`help`:** Displays a list of available commands.
*   **`exit`:** Exits the application.

**Example Workflow:**

1.  **`create notes`:** Creates a file named `notes.txt`.
2.  **`edit notes`:** Opens `notes.txt` for editing.
3. You select to change the first line.
4.  **Type some text, use backspace to correct, press Enter when you are finish with a line:**
5.  **Press ESC:** Saves the changes and exits the editor.
6.  **`read notes`:** Displays the contents of `notes.txt` with line numbers.
7. **`cd ..`** Go back one directory
8. **`list`** Display the files
9.  **`exit`:** Quits Vig.

## Limitations

*   **Basic Editing:**  The editor is line-based, not a full-screen editor like Vim or Nano.  You edit one line at a time.
*   **No Syntax Highlighting:**  There's no syntax highlighting for different programming languages.
*   **No Undo/Redo:**  There are no undo/redo capabilities.
*   **No Search/Replace**: There is no search and replace features.
*   **Small Files:** Intended for relatively small text files.

## Contributing

Contributions are welcome!  If you have suggestions for improvements or find any bugs, please feel free to open an issue or submit a pull request.

## License
NOT AVIALABLE YET!!!
