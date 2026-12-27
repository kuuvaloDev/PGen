import sys
import subprocess
from pathlib import Path

def file_creation(file, file_path, namespace, version):
    version = version.replace(".", ", ")
    if file == "load_json":
        content = Datapack_text["load_json"].replace("<namespace>", namespace)
    elif file == "tick_json":
        content = Datapack_text["tick_json"].replace("<namespace>", namespace)
    elif file == "load_function":
        content = Datapack_text["load_function"]
    elif file == "tick_function":
        content = Datapack_text["tick_function"]
    elif file == "mcmeta_file":
        content = Datapack_text["mcmeta_file"].replace("<namespace>", namespace).replace("<version>", version)
    else:
        print(f"Unknown file type: {file}")
        return

    with open(file_path, 'w', encoding="utf-8") as f:
        f.write(content)

def Help():
    print("=========================================\nProject Generator Help\n=========================================\n")
    print("Commands:")
    print("\033[92m  [Programming Projects]")
    print("\033[95m  c# \033[93m<project name>              \033[0m- Generate a C# project")
    print("\033[95m  wpf \033[93m<project name>             \033[0m- Generate a WPF project")
    print("\033[95m  git \033[93m<path>                     \033[0m- Initialize a new Git repository in the specified directory")
    print("\n\033[92m  [Minecraft Projects] (Supports versions 1.21.11-26.4.1)")
    print("\033[95m  datapack \033[93m<version> \033[93m<name>      \033[0m- Generate a Minecraft datapack for the specified version")
    print("\n\033[92m  [Other]")
    print("\033[95m  folder \033[93m<path>                  \033[0m- Create a new folder structure for your project")
    print("\033[95m  help                           \033[0m- Display this help message")

def CSharp():
    if len(sys.argv) > 2 and sys.argv[2] != "":
        project_name = sys.argv[2]
        print(repr(sys.argv))

        output_path = Path.home() / "Development" / "C#" / project_name #Creates the path
        
        subprocess.run([
            "dotnet", "new", "console",
            "-n", project_name,
            "-o", str(output_path)
        ], check=True)
    else:
        print("Please provide a project name after 'c# '")

def WPF():
    if len(sys.argv) > 2 and sys.argv[2] != "":
        project_name = sys.argv[2]

        output_path = Path.home() / "Development" / "C#" / "WPF" / project_name #Creates the path
        
        subprocess.run([
            "dotnet", "new", "wpf",
            "-n", project_name,
            "-o", str(output_path)
        ], check=True)
    else:
        print("Please provide a project name after 'wpf '")

def DataPack():
    if len(sys.argv) > 2 and sys.argv[2] != "":
        version = sys.argv[2]

        if version in Datapack_versions:
            version_number = Datapack_versions[version]
        else:
            print(f"Sorry We dont Support ver. {version}, Please use versions 1.21.11-26.4.1")
            return
    else:
        print("Please provide a version after 'datapack '")
        return

    if len(sys.argv) > 3 and sys.argv[3] != "":
        project_name = sys.argv[3].lower().replace(" ", "_")

        minecraft_path = Path.home() / "Desktop" / project_name / "data" / "minecraft" / "tags" / "function"
        name_path = Path.home() / "Desktop" / project_name / "data" / project_name / "function"

        minecraft_path.mkdir(parents=True, exist_ok=True)
        name_path.mkdir(parents=True, exist_ok=True)

        mcmeta_file = Path.home() / "Desktop" / project_name / "pack.mcmeta"
        load_json = Path(minecraft_path, "load.json")
        tick_json = Path(minecraft_path, "tick.json")
        load_function = Path(name_path, "load.mcfunction")
        tick_function = Path(name_path, "tick.mcfunction")

        file_creation("load_json", load_json, project_name, version_number)
        file_creation("tick_json", tick_json, project_name, version_number)
        file_creation("load_function", load_function, project_name, version_number)
        file_creation("tick_function", tick_function, project_name, version_number)
        file_creation("mcmeta_file", mcmeta_file, project_name, version_number)
    else:
        print("Please provide a project name after the version.")
        return

    print("Generating Minecraft resource pack...")

def Folder():
    if len(sys.argv) > 2 and sys.argv[2] != "":
        user_path = sys.argv[2]
        try:
            user_path = Path(user_path)

            if not user_path.is_absolute():
                user_path = Path.home() / user_path

            user_path.mkdir(parents=True, exist_ok=True)
            print(f"Folder structure created at: {user_path}")
        except (TypeError, ValueError):
            print("Invalid path!\nPlease provide a valid path either as an absolute path or relative to your home directory.")
        except PermissionError:
            print("Permission denied!\nPlease check your permissions for the specified path.")
        except Exception as e:
            print(f"An error occurred while creating the folder structure: {e}")
    else:
        print("Please provide a path after 'folder '")

def Git():
    if len(sys.argv) > 2 and sys.argv[2] != "":
        user_path = sys.argv[2]

        user_path = Path(user_path)
        
        if not user_path.is_absolute():
            user_path = Path.home() / user_path
                
        subprocess.run([
            "git", "init", str(user_path)
        ], check=True)
    else:
        print("Please provide a path to the project directory after 'git '")

commands = {
    "": Help,
    "help": Help,
    "c#": CSharp,
    "wpf": WPF,
    "datapack": DataPack,
    "folder": Folder,
    "git": Git,
}


Datapack_versions = {
    "1.21.11": "94.1",
    "26.1": "101.1",
    "26.1.1": "101.1",
    "26.1.2": "101.1",
    "26.2": "107.1",
    "26.3": "121.0",
    "26.4": "129.0",
    "26.4.1": "129.0"
}

Datapack_text = {
    "load_json": "{\n  \"values\": [\n    \"<namespace>:load\"\n  ]\n}",
    "tick_json": "{\n  \"values\": [\n    \"<namespace>:tick\"\n  ]\n}",
    "load_function": "say Datapack Loaded!\n",
    "tick_function": "# Tick function\n",
    "mcmeta_file": "{\n  \"pack\": {\n    \"description\": \"A Minecraft Datapack\",\n    \"min_format\": [<version>],\n    \"max_format\": [<version>]\n  }\n}"
}

if sys.argv[1].lower().strip() in commands:
    commands[sys.argv[1].lower().strip()]()
else:
    print(f"Unknown command: {sys.argv[1]}\nUse 'help' to see the list of available commands.")