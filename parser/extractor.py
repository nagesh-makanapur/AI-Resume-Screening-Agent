from parser.pdf_parser import PDFParser
from parser.docx_parser import DOCXParser
from utils.file_loader import FileLoader


class ResumeExtractor:

    @staticmethod
    def extract(file_path):

        extension = FileLoader.get_extension(file_path)

        if extension == ".pdf":
            return PDFParser.extract_text(file_path)

        elif extension == ".docx":
            return DOCXParser.extract_text(file_path)

        else:
            raise Exception(
                "Unsupported File Format. Use PDF or DOCX."
            )