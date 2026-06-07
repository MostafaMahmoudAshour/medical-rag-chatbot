import re

class TextCleaner:
    """
    Cleans extracted PDF text
    """

    @staticmethod
    def clean(text: str) -> str:
        # remove extra spaces
        text = re.sub(r"\s+", " ", text)

        # remove leading & trailing spaces
        text = text.strip()

        return text