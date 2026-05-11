from configparser import ConfigParser


class ReadConfig:

    config = ConfigParser()

    config.read("./configuration/config.ini")

    @staticmethod
    def getApplicationURL():

        return ReadConfig.config.get(
            "common info",
            "baseURL"
        )

    @staticmethod
    def getUseremail():

        return ReadConfig.config.get(
            "common info",
            "username"
        )

    @staticmethod
    def getPassword():

        return ReadConfig.config.get(
            "common info",
            "password"
        )