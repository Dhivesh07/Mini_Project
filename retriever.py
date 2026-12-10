
import os
def load_documents():
    documents = {}
    folder_path = os.path.join(
        os.path.dirname(__file__),
        "documents"
    )
    if not os.path.exists(folder_path):
        raise FileNotFoundError(
            "Documents folder not found!"
        )
    for filename in os.listdir(folder_path):
        file_path = os.path.join(
            folder_path,
            filename
        )
        if os.path.isfile(file_path):
            try:
                with open(
                    file_path,
                    "r",
                    encoding="utf-8"
                ) as file:
                    content = file.read().strip()
                    if content:
                        documents[filename] = content
            except UnicodeDecodeError:
                continue
    return documents
