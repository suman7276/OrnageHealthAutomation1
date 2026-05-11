import logging
import os


class LogGen:

    @staticmethod
    def loggen():

        log_path = os.path.join(
            os.getcwd(),
            "logs",
            "automation.log"
        )

        logging.basicConfig(
            filename=log_path,
            format='%(asctime)s - %(levelname)s - %(message)s',
            datefmt='%m/%d/%Y %I:%M:%S %p',
            level=logging.INFO,
            force=True
        )

        logger = logging.getLogger()

        return logger