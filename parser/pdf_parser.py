import pdfplumber


class PDFParser:

    @staticmethod
    def extract_text(file_path: str) -> str:
        """
        Extract text from a PDF file.

        Args:
            file_path (str): Path to PDF.

        Returns:
            str: Extracted text.
        """

        text = ""

        try:

            with pdfplumber.open(file_path) as pdf:

                for page in pdf.pages:

                    page_text = page.extract_text()

                    if page_text:
                        text += page_text + "\n"

        except Exception as e:

            print(f"PDF Parsing Error: {e}")

        return text.strip()