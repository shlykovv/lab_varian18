import os
import uuid

from werkzeug.datastructures import FileStorage


def is_allowed_file(filename: str, allowed_extensions: set[str]) -> bool:
    return "." in filename and filename.rsplit(".", 1)[1].lower() in allowed_extensions


def save_uploaded_file(file: FileStorage, upload_folder: str) -> str:
    extension = file.filename.rsplit(".", 1)[1].lower()
    filename = f"{uuid.uuid4().hex}.{extension}"

    path = os.path.join(upload_folder, filename)
    file.save(path)

    return filename