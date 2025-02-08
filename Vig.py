import os
import msvcrt
import sys
import time
import platform


def edit_file_msvcrt(filename, directory="."):
    filepath = os.path.join(directory, filename)
    try:
        with open(filepath, "r") as f:
            lines = f.read().splitlines()
    except FileNotFoundError:
        lines = [""]
    except Exception as e:
        print(f"An error occurred: {e}")
        return

    print("Editing file. Press ESC to save and exit.")
    print("Use arrow keys to navigate, Backspace to delete, Enter to confirm line edit.")

    while True:
        try:
            row_str = input(
                f"Enter line number to edit (1-{len(lines) if lines else 1}, or 'new' for a new line): "
            )
            if row_str.lower() == "new":
                lines.append("")
                row = len(lines) - 1
                break
            row = int(row_str) - 1
            if 0 <= row < len(lines):
                break
            else:
                print(
                    f"Invalid line number. Please enter a number between 1 and {len(lines)}."
                )
        except ValueError:
            print("Invalid input. Please enter a number or 'new'.")

    while True:
        print(f"Line {row + 1}: {lines[row] if row < len(lines) else ''}", end="", flush=True)
        col = len(lines[row]) if row < len(lines) else 0

        while True:
            char = msvcrt.getch()

            if char == b"\x1b":
                try:
                    with open(filepath, "w") as f:
                        f.write("\n".join(lines))
                    print(f"\nFile '{filename}' saved.")
                except Exception as e:
                    print(f"Error while saving: {e}")
                return

            elif char == b"\r":
                break

            elif char == b"\x08":
                if col > 0:
                    lines[row] = lines[row][: col - 1] + lines[row][col:]
                    col -= 1
                    print("\b \b", end="", flush=True)
            elif char == b"\xe0":
                char = msvcrt.getch()
                if char == b"H":
                    if row > 0:
                        row -= 1
                        print("\r\033[K", end="", flush=True)
                        break
                elif char == b"P":
                    if row < len(lines) - 1:
                        row += 1
                        print("\r\033[K", end="", flush=True)
                        break
                elif char == b"K":
                    if col > 0:
                        col -= 1
                        print("\b", end="", flush=True)
                elif char == b"M":
                    if col < len(lines[row]):
                        col += 1
                        print(lines[row][col - 1], end="", flush=True)

            elif char >= b" " and char <= b"~":
                char_str = char.decode("utf-8")
                lines[row] = lines[row][:col] + char_str + lines[row][col:]
                print(lines[row][col:], end="", flush=True)
                col += 1
                for i in range(col, len(lines[row])):
                    print("\b", end="", flush=True)
        print("\r\033[K", end="", flush=True)


def create_file(filename, directory="."):
    filepath = os.path.join(directory, filename)
    try:
        with open(filepath, "x") as f:
            print(f"File '{filename}' created successfully in '{directory}'.")
    except FileExistsError:
        print(f"Error: File '{filename}' already exists in '{directory}'.")
    except Exception as e:
        print(f"An unexpected error occurred: {e}")


def read_file(filename, directory="."):
    filepath = os.path.join(directory, filename)
    try:
        with open(filepath, "r") as f:
            lines = f.read().splitlines()

        max_line_num = len(lines)
        num_width = len(str(max_line_num))

        for i, line in enumerate(lines):
            print(f"{i + 1:<{num_width}}:   {line}")

    except FileNotFoundError:
        print(f"Error: File '{filename}' not found in '{directory}'.")
    except Exception as e:
        print(f"An unexpected error occurred: {e}")


def list_files(directory="."):
    try:
        files = [
            f
            for f in os.listdir(directory)
            if os.path.isfile(os.path.join(directory, f)) and f.endswith(".txt")
        ]
        if files:
            print(f"Available text files in '{directory}':")
            for f in files:
                print(f"- {f}")
        else:
            print(f"No text files found in '{directory}'.")
    except FileNotFoundError:
        print(f"Error: Directory '{directory}' not found.")
    except Exception as e:
        print(f"An unexpected error occurred: {e}")


def clear_screen():
    """Clears the terminal screen."""
    os.system("cls" if platform.system() == "Windows" else "clear")


def delete_file(filename, directory="."):
    """Deletes a file."""
    filepath = os.path.join(directory, filename)
    try:
        os.remove(filepath)
        print(f"File '{filename}' deleted successfully.")
    except FileNotFoundError:
        print(f"Error: File '{filename}' not found in '{directory}'.")
    except Exception as e:
        print(f"An error occurred while deleting: {e}")


def print_working_directory():
    """Prints the current working directory."""
    print(f"Current directory: {os.getcwd()}")

def main():
    current_directory = "."

    welcome_message = r"""
 __      __   _               _____       __    ___      
 \ \    / /__| |__ ___ __    |_   _|___   \ \  / (_)  __ _ 
  \ \/\/ / -_) / _/ _ \___|    | |/ _ \    \ \/ /| | / _` |
   \_/\_/\___|_\__\___/        |_|\___/     \__/ |_| \__, |
                                                      |___/ 
"""
    print(welcome_message)
    print("Welcome to Vin - Your CLI Text Editor")
    time.sleep(1.5)

    while True:
        command_input = input("> ").strip().lower()
        command_parts = command_input.split()

        if not command_parts:
            continue

        command = command_parts[0]

        if command == "exit":
            break
        elif command == "help":
            print(
                "Available commands: create, read, edit, list, cd, clear, delete, pwd, exit, help"
            )  # Updated help
        elif command == "cd":
            if len(command_parts) > 1:
                new_directory = command_parts[1]
                if new_directory == "..":
                    try:
                        current_directory = os.path.abspath(
                            os.path.join(current_directory, os.pardir)
                        )
                        os.chdir(current_directory)
                    except Exception as e:
                        print(f"Error changing directory: {e}")
                else:
                    try:
                        new_directory_abs = os.path.abspath(
                            os.path.join(current_directory, new_directory)
                        )
                        os.chdir(new_directory_abs)
                        current_directory = os.getcwd()
                    except FileNotFoundError:
                        print(f"Error: Directory '{new_directory}' not found.")
                    except NotADirectoryError:
                        print(f"Error: '{new_directory}' is not a directory.")
            else:
                print("Usage: cd <directory> or cd ..")

        elif command in ("create", "read", "edit"):
            if len(command_parts) > 1:
                filename = command_parts[1]
                if not filename.endswith(".txt"):
                    filename += ".txt"
                if command == "create":
                    create_file(filename, current_directory)
                elif command == "read":
                    read_file(filename, current_directory)
                elif command == "edit":
                    edit_file_msvcrt(filename, current_directory)
            else:
                print(f"Error: Filename is required for '{command}' command.")
        elif command == "list":
            if len(command_parts) > 1:
                directory = command_parts[1]
                try:
                    new_directory_abs = os.path.abspath(
                        os.path.join(current_directory, directory)
                    )
                    list_files(new_directory_abs)
                except Exception as e:
                    print("Error while listing the files")
            else:
                list_files(current_directory)
        elif command == "clear":
            clear_screen()
        elif command == "delete":  # Added delete command
            if len(command_parts) > 1:
                filename = command_parts[1]
                if not filename.endswith(".txt"):
                    filename += ".txt"
                delete_file(filename, current_directory)
            else:
                print("Error: Filename is required for 'delete' command.")
        elif command == "pwd":  # Added pwd command
            print_working_directory()
        else:
            print(f"Invalid command: {command}. Type 'help' for a list of commands.")


if __name__ == "__main__":
    main()