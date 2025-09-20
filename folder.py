import os

def create_directory_structure():
    """
    Creates the directory structure for the highland_admin_portal project.
    """
    base_dir = "highland_admin_portal"
    
    # Define the full paths for all directories and files
    dirs_to_create = [
        os.path.join(base_dir, "app", "templates"),
        os.path.join(base_dir, "app", "static"),
    ]
    
    files_to_create = {
        os.path.join(base_dir, "app", "templates"): [
            "base.html",
            "login.html",
            "dashboard.html",
            "callsheets.html",
            "returns_form.html",
            "branded_stock.html",
            "invoice_correction.html",
            "special_order.html",
        ],
        os.path.join(base_dir, "app", "static"): [
            "style.css",
        ],
        os.path.join(base_dir, "app"): [
            "__init__.py",
            "models.py",
            "forms.py",
            "routes.py",
        ],
        base_dir: [
            "config.py",
            "run.py",
            "requirements.txt",
        ],
    }
    
    # Create all directories first
    for dir_path in dirs_to_create:
        os.makedirs(dir_path, exist_ok=True)
        print(f"Created directory: {dir_path}")

    # Create all files
    for dir_path, files in files_to_create.items():
        for file_name in files:
            file_path = os.path.join(dir_path, file_name)
            with open(file_path, "w") as f:
                pass  # Create an empty file
            print(f"Created file: {file_path}")

if __name__ == "__main__":
    create_directory_structure()