import os
import shutil
import sys

def get_file_category(extension):
    """
    Klassifiziert eine Dateiendung in eine Kategorie.
    """
    extension = extension.lower()
    if extension in ('.jpg', '.jpeg', '.png', '.gif', '.bmp', '.tiff', '.webp', '.svg'):
        return 'Bilder'
    elif extension in ('.doc', '.docx', '.pdf', '.txt', '.rtf', '.odt', '.xls', '.xlsx', '.ppt', '.pptx', '.csv'):
        return 'Dokumente'
    elif extension in ('.mp4', '.mov', '.avi', '.mkv', '.flv', '.wmv', '.webm'):
        return 'Videos'
    elif extension in ('.mp3', '.wav', '.flac', '.aac', '.ogg', '.wma'):
        return 'Musik'
    elif extension in ('.zip', '.rar', '.7z', '.tar', '.gz'):
        return 'Archive'
    elif extension in ('.exe', '.msi', '.dmg', '.appimage'):
        return 'Programme'
    elif extension in ('.py', '.js', '.html', '.css', '.java', '.c', '.cpp', '.php', '.json', '.xml'):
        return 'Code'
    else:
        return 'Andere'

def organize_directory(source_dir):
    """
    Organisiert die Dateien im angegebenen Verzeichnis in Unterordner nach Dateityp.
    """
    if not os.path.isdir(source_dir):
        print(f"Fehler: Das Verzeichnis '{source_dir}' existiert nicht oder ist kein Verzeichnis.")
        return

    print(f"Starte Organisation des Verzeichnisses: '{source_dir}'")

    for filename in os.listdir(source_dir):
        source_path = os.path.join(source_dir, filename)

        # Überspringe Verzeichnisse und versteckte Dateien
        if os.path.isdir(source_path):
            print(f"  Überspringe Verzeichnis: '{filename}'")
            continue
        # Überspringe versteckte Dateien (beginnen mit '.') auf Unix-ähnlichen Systemen
        if filename.startswith('.') and filename != '.' and filename != '..':
            print(f"  Überspringe versteckte Datei: '{filename}'")
            continue

        file_name, file_extension = os.path.splitext(filename)
        category = get_file_category(file_extension)

        destination_folder = os.path.join(source_dir, category)

        # Erstelle Zielordner, falls nicht vorhanden
        try:
            os.makedirs(destination_folder, exist_ok=True)
        except OSError as e:
            print(f"  Fehler beim Erstellen des Ordners '{destination_folder}': {e}")
            continue

        destination_path = os.path.join(destination_folder, filename)

        # Verschiebe die Datei
        try:
            # Behandle potenzielle doppelte Dateinamen im Zielordner
            if os.path.exists(destination_path):
                base, ext = os.path.splitext(filename)
                counter = 1
                while os.path.exists(os.path.join(destination_folder, f"{base}_{counter}{ext}")):
                    counter += 1
                destination_path = os.path.join(destination_folder, f"{base}_{counter}{ext}")
                print(f"  Datei '{filename}' existiert bereits. Umbenannt zu '{os.path.basename(destination_path)}'")

            shutil.move(source_path, destination_path)
            print(f"  Verschoben: '{filename}' -> '{category}/'")
        except shutil.Error as e:
            print(f"  Fehler beim Verschieben von '{filename}': {e}")
        except Exception as e:
            print(f"  Ein unerwarteter Fehler ist aufgetreten bei '{filename}': {e}")

    print(f"Organisation des Verzeichnisses '{source_dir}' abgeschlossen.")

if __name__ == '__main__':
    if len(sys.argv) > 1:
        target_directory = sys.argv[1]
    else:
        # Wenn kein Verzeichnis als Argument angegeben wurde, interaktiv fragen
        current_dir = os.getcwd()
        print(f"Kein Verzeichnis als Argument angegeben.\nMöchten Sie den aktuellen Ordner organisieren: '{current_dir}'?")
        response = input("Ja (j) / Nein (n): ").lower()
        if response == 'j':
            target_directory = current_dir
        else:
            target_directory = input("Bitte geben Sie den Pfad zum zu organisierenden Verzeichnis ein: ")
            if not target_directory:
                print("Kein Verzeichnis angegeben. Beende Skript.")
                sys.exit(1)

    organize_directory(target_directory)
