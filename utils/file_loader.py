import os


class FileLoader:

    @staticmethod
    def get_extension(file_path):

        return os.path.splitext(file_path)[1].lower()