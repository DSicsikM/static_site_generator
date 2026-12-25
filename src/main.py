import os
import shutil
import sys

from markdown_to_HTML import generate_pages_recursive

project_path = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
docs_path = os.path.join(project_path, "docs")
static_path = os.path.join(project_path, "static")

def main():
    #Grabbing first argument from command line or defaulting to "/" if no argument is provided
    if sys.argv[1:]:
        basepath = sys.argv[1]
    else:
        basepath = "/"

    just_created = False
    # Check if the docs path exists
    if not os.path.exists(docs_path):
        os.makedirs(docs_path)
        print(f"Created directory: {docs_path}")
        just_created = True

    # List all files in the docs path
    files = os.listdir(docs_path)
    print(f"Files in {docs_path}:")
    for file in files:
        print(f"- {file}")

    #Deleting all files in directoy if necessary
    if not just_created:
        for file in files:
            file_path = os.path.join(docs_path, file)
            try:
                if os.path.isfile(file_path):
                    os.remove(file_path)
                    print(f"Deleted file: {file_path}")
                elif os.path.isdir(file_path):
                    shutil.rmtree(file_path)  # This will remove the directory and all its contents
                    print(f"Deleted directory and its contents: {file_path}")
            except Exception as e:
                print(f"Error deleting {file_path}: {e}")

    #Recursively copy files from static directory to docs path
    copy_directory(static_path, docs_path)

    #Generating page
    generate_pages_recursive(
        dir_path_content=os.path.join(project_path, "content"),
        template_path=os.path.join(project_path, "template.html"),
        dest_dir_path=docs_path,
        basepath=basepath
    )

    
    

    

def copy_directory(src, dest):
    #Copying files from static directory to docs path
    for file in os.listdir(src):
        file_path = os.path.join(src, file)
        if os.path.isfile(file_path):
            shutil.copy(file_path, dest)
            print(f"Copied file: {file} to {dest}")
        else:
            new_dest = os.path.join(dest, file)
            if not os.path.exists(new_dest):
                os.makedirs(new_dest)
                print(f"Created directory: {new_dest}")
            copy_directory(file_path, new_dest)
    print(f"Finished copying files from {src} to {dest}")
        

if __name__ == "__main__":
    main()