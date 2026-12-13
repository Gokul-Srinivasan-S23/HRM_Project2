import configparser


# Helper class to read settings from config/config.ini
class ReadConfig:
    config = configparser.ConfigParser()
    config.read("config/config.ini")

    @staticmethod
    def get_base_url():
        return ReadConfig.config.get("app_info", "base_url")

    @staticmethod
    def get_username():
        return ReadConfig.config.get("app_info", "username")

    @staticmethod
    def get_password():
        return ReadConfig.config.get("app_info", "password")

    @staticmethod
    def get_browser():
        return ReadConfig.config.get("app_info", "browser")

    @staticmethod
    def get_explicit_wait():
        return ReadConfig.config.getint("app_info", "explicit_wait")
