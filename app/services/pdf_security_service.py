import os

from pypdf import PdfReader
from pypdf import PdfWriter


class PDFSecurityService:

    @staticmethod
    def is_pdf_encrypted(
        file_path: str
    ) -> bool:

        try:

            reader = PdfReader(
                file_path
            )

            return reader.is_encrypted

        except Exception as e:

            raise Exception(
                f"Unable to check PDF encryption: {str(e)}"
            )

    @staticmethod
    def decrypt_pdf(
        file_path: str,
        password: str
    ) -> str:

        try:

            reader = PdfReader(
                file_path
            )

            # Not encrypted
            if not reader.is_encrypted:

                return file_path

            # Try password
            result = reader.decrypt(
                password
            )

            print(
                "Decrypt Result:",
                result
            )

            if result == 0:

                raise Exception(
                    "Invalid PDF password"
                )

            os.makedirs(
                "temp",
                exist_ok=True
            )

            output_path = os.path.join(
                "temp",
                f"decrypted_{os.path.basename(file_path)}"
            )

            writer = PdfWriter()

            for page in reader.pages:

                writer.add_page(page)

            with open(
                output_path,
                "wb"
            ) as output_file:

                writer.write(
                    output_file
                )

            return output_path

        except Exception as e:

            raise Exception(
                f"PDF decryption failed: {str(e)}"
            )