import os
from langchain_community.document_loaders import (PyPDFLoader,TextLoader,CSVLoader, Docx2txtLoader,UnstructuredExcelLoader, UnstructuredPowerPointLoader, UnstructuredHTMLLoader, JSONLoader,UnstructuredXMLLoader, UnstructuredEmailLoader)
def get_loader(file_path: str):
    extension = os.path.splitext(file_path)[1].lower()
    if extension == ".pdf":
        return PyPDFLoader(file_path)

    elif extension == ".docx":
        return Docx2txtLoader(file_path)

    elif extension == ".txt":
        return TextLoader(file_path, encoding="utf-8")

    elif extension == ".csv":
        return CSVLoader(file_path)

    elif extension in [".xlsx", ".xls"]:
        return UnstructuredExcelLoader(file_path)

    elif extension in [".ppt", ".pptx"]:
        return UnstructuredPowerPointLoader(file_path)

    elif extension in [".html", ".htm"]:
        return UnstructuredHTMLLoader(file_path)

    elif extension == ".json":
        return JSONLoader(file_path=file_path, jq_schema=".", text_content=False)

    elif extension == ".xml":
        return UnstructuredXMLLoader(file_path)

    elif extension == ".eml":
        return UnstructuredEmailLoader(file_path)

    else:
        raise ValueError( f"Unsupported file type: {extension}")
           
        