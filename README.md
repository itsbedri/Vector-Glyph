# Vector-Glyph (vig)
CLI (command line utility) 


# Vig - Your Minimalist CLI Text Editor

Vig is a simple, command-line text editor built in Python. It provides basic file creation, reading, editing, listing, and deletion capabilities, all within your terminal.  It's designed to be lightweight and easy to use, with no external dependencies (after building the executable).

## Features

*   **Create:** Create new text files.
*   **Read:** View the contents of text files with line numbers.
*   **Edit:** Modify existing text files using a line-by-line editor with arrow key navigation, backspace, and Enter key support.
*   **List:** List available text files in the current directory (or a specified directory).
*   **Change Directory (cd):** Navigate between directories within the editor (`cd <directory>` or `cd ..`).
*   **Clear:** Clear the terminal screen.
*   **Delete:** Delete text files.
*   **pwd:** Print the current working directory.
*   **Cross Platform:** Works on Linux, macOS, and Windows.

## Installation

**Option 1: Pre-built Executable (Easiest)**

   *   Download the `Vig.exe` file (for Windows) from the Releases section of this repository.  (Or the appropriate executable for your OS if provided).  _Note: You as the project owner will need to create and upload these releases._

**Option 2: From Source (Requires Python)**

1.  **Prerequisites:** You need Python 3 installed on your system.
2.  **Download:** Clone this repository or download the `Vig.py` file.
3.  **Build Executable (Recommended):**

    *   Install PyInstaller:
        ```bash
        pip install pyinstaller
        ```
    *   Build the executable:
        ```bash
        pyinstaller --onefile --hidden-import msvcrt Vig.py
        ```
        This will create a standalone executable (`Vig.exe` on Windows, `Vig` on Linux/macOS) in the `dist` folder. The `--onefile` option creates a single file, and `--hidden-import msvcrt` is often needed on Windows.

4.  **Run:**

    *   **Executable:** Navigate to the `dist` folder (or wherever you placed the executable) and run it (e.g., `./Vig` on Linux/macOS, `Vig.exe` on Windows).
    *   **From Source:**  Navigate to the directory containing `Vig.py` and run:
        ```bash
        python Vig.py
        ```

## Usage

Once you run Vig, you'll be presented with a `>` prompt. Here are the available commands:

*   **`create <filename>`:** Creates a new text file. The `.txt` extension is added automatically.  Example: `create myfile`.
*   **`read <filename>`:** Reads and displays the contents of a text file with line numbers. Example: `read myfile`.
*   **`edit <filename>`:** Opens a text file for editing.
    *   Enter the line number to edit, or type 'new' to append to the end.
    *   Use arrow keys to move within the line.
    *   Use Backspace to delete.
    *   Press Enter to *confirm changes to the current line*.
    *   Press ESC to save and exit.
*   **`list [<directory>]`:** Lists `.txt` files.  Without an argument, it lists files in the current directory.  With a directory argument, it lists files in that directory. Example: `list mydocs`.
*   **`cd <directory>` or `cd ..`:** Changes the directory.  `cd ..` goes up one level. Example: `cd documents`.
*   **`clear`:** Clears the terminal screen.
*   **`delete <filename>`:** Deletes a text file. The `.txt` extension is added automatically if omitted. Example: `delete myfile`.
*   **`pwd`:** Prints the current working directory.
*   **`help`:** Shows available commands.
*   **`exit`:** Quits Vig.

**Example Workflow:**

1.  `create notes`  (Creates `notes.txt`)
2.  `edit notes`
3.  Enter line number `1` (or `new` to add a new line).
4.  Type your text, use backspace to correct, and press Enter to confirm the line.
5.  Press ESC to save and exit.
6.  `read notes` (Displays `notes.txt` with line numbers).
7.  `cd ..` (Goes up one directory).
8.  `pwd` (Prints the current working directory path).
9.  `list` (Lists files in the new current directory).
10. `delete notes` (Deletes `notes.txt`).
11. `clear` (Clears the screen)
12. `exit` (Quits Vig).

## Limitations

*   **Basic Editing:** Line-based editing only, not full-screen.
*   **No Syntax Highlighting:** No support for language-specific highlighting.
*   **No Undo/Redo:** No undo or redo functionality.
*   **No Search/Replace:** No search and replace features.
*   **Small Files:** Best suited for smaller text files.

## Contributing

Contributions are welcome! Open an issue or submit a pull request for bug fixes, feature suggestions, or improvements.

## License

[MIT License](LICENSE)  (Remember to create a LICENSE file with the MIT License text).
