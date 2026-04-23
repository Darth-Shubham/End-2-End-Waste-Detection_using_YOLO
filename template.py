import os
from pathlib import Path
import logging

logging.basicConfig(level=logging.INFO, format='[%(asctime)s]: %(message)s:')

project_name = "WasteDetection"

list_of_files = [
    ".github/workflows/.gitkeep", # Adding temp gitkeep which will be replaced by a proper YAML file later
    "data/.gitkeep", # passed images to backed are saved in this folder
    f"{project_name}/__init__.py", # Project folder constructor file
    f"{project_name}/components/__init__.py",
    f"{project_name}/components/data_ingestion.py",
    f"{project_name}/components/data_validation.py",
    f"{project_name}/components/model_trainer.py",
    f"{project_name}/constant/__init__.py",
    f"{project_name}/constant/training_pipeline/__init__.py",
    f"{project_name}/constant/application.py",
    f"{project_name}/entity/config_entity.py",
    f"{project_name}/entity/artifact_entity.py",
    f"{project_name}/exception/__intit__.py",
    f"{project_name}/logger/__intit__.py",
    f"{project_name}/pipeline/__intit__.py",
    f"{project_name}/pipeline/training_pipeline.py",
    f"{project_name}/utils/__intit__.py",
    f"{project_name}/utils/main_utils.py",
    "research/trials.ipynb"
    "templates/index.html",
    "app.py",
    "Dockerfile",
    "requirement.txt",
    "setup.py"
]

# creating files from template

for filePath in list_of_files:
    filePath = Path(filePath) #To automatically detect and change the path in template to System's OS path format

    folder, filename = os.path.split(filePath) # Splitting the folder and filenames

    if folder != "":
        os.makedirs(folder, exist_ok=True)
        logging.info(f"Creating Folder {folder} for the file {filename}")
    
    if(not os.path.exists(filename) or os.path.getsize(filename) == 0):
        with open(filePath, 'w') as f:
            pass
            logging.info(f"Creating empty file: {filename}")

    else:
        logging.info(f"{filename} Already exists")