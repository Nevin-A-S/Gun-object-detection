import os
import shutil
import zipfile

import kagglehub

from config.data_ingestion_config import DATASET_NAME, TARGET_DIR
from src.custom_exception import CustomException
from src.logger import get_logger

logger = get_logger(__name__)


class DataIngestion:
    def __init__(self, dataset_name: str, target_dir: str) -> None:
        self.dataset_name = dataset_name
        self.target_dir = target_dir

    def create_raw_dir(self) -> str:
        """
        Create the target directory for raw data if it does not exist.
        """
        try:
            os.makedirs(self.target_dir, exist_ok=True)
            logger.info(f"Created directory: {self.target_dir}")
            return self.target_dir
        except Exception as e:
            raise CustomException(f"Failed to create directory {self.target_dir}", e)

    def extract_images_and_labels(self, path: str, raw_dir: str):
        try:
            if path.endswith(".zip"):
                with zipfile.ZipFile(path, "r") as zip_ref:
                    zip_ref.extractall(raw_dir)
                    logger.info(f"Extracted files from {path} to {raw_dir}")

            images_folder = os.path.join(path, "images")
            labels_folder = os.path.join(path, "labels")

            if os.path.exists(images_folder):
                shutil.move(images_folder, os.path.join(raw_dir, "images"))
                logger.info(
                    f"Moved images from {images_folder} to {os.path.join(raw_dir, 'images')}"
                )
            else:
                logger.warning(f"Images folder {images_folder} does not exist.")

            if os.path.exists(labels_folder):
                shutil.move(labels_folder, os.path.join(raw_dir, "labels"))
                logger.info(
                    f"Moved labels from {labels_folder} to {os.path.join(raw_dir, 'labels')}"
                )
            else:
                logger.warning(f"Labels folder {labels_folder} does not exist.")

        except zipfile.BadZipFile as e:
            logger.error(f"Bad zip file: {path}. Error: {e}")
            raise CustomException("Error extracting zip file ", e)

        except Exception as e:
            logger.error(f"Error extracting files from {path}. Error: {e}")
            raise CustomException("Error extracting files from ", e)

    def download_dataset(self, raw_dir: str) -> None:
        try:
            path = kagglehub.dataset_download(self.dataset_name)
            logger.info(f"Downloaded dataset {self.dataset_name} to {path}")
            self.extract_images_and_labels(path, raw_dir)

        except Exception as e:
            logger.error(f"Error downloading dataset {self.dataset_name}. Error: {e}")
            raise CustomException(f"Error downloading dataset {self.dataset_name}", e)

    def run(self) -> None:
        """
        Run the data ingestion process.
        """
        try:
            raw_dir = self.create_raw_dir()
            self.download_dataset(raw_dir)
            logger.info("Data ingestion completed successfully.")
        except Exception as e:
            logger.error(f"An unexpected error occurred during data ingestion: {e}")
            raise CustomException(
                "An unexpected error occurred during data ingestion", e
            )


if __name__ == "__main__":
    data_ingestion = DataIngestion(DATASET_NAME, TARGET_DIR)
    data_ingestion.run()
