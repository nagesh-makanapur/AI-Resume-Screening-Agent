from docx import Document


class DOCXParser:

    @staticmethod
    def extract_text(file_path: str) -> str:

        text = ""

        try:

            document = Document(file_path)

            for para in document.paragraphs:
                text += para.text + "\n"

        except Exception as e:

            print(f"DOCX Parsing Error: {e}")

        return text.strip()