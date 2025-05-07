import json

from typing_extensions import Optional

from config import DB_FILENAME



class DBManager:
    def __init__(self, filename: str):
        self.filename = filename
        try:
            self._get_data()
        except FileNotFoundError:
            with open(filename, "w", encoding="utf-8") as f:
                self.data = {"users_info": {}}
                json.dump(self.data, f)

    @staticmethod
    def auto_save(func: callable):
        def wrapper(self: "DBManager", *args, **kwargs):
            self._get_data()
            result = func(self, *args, **kwargs)
            self._save_data()
            return result
        return wrapper

    def _get_data(self):
        with open(self.filename, "r", encoding="utf-8") as f:
            self.data = json.load(f)

    def _save_data(self):
        with open(self.filename, "w", encoding="utf-8") as f:
            json.dump(self.data, f)

    def _create_user_profile(self):
        return {"warns": 0, "data": "", "nick": ""}

    @auto_save
    def set_warns(self, user_id: int, warns: int):
        if user_id in self.data["users_info"]:
            self.data["users_info"][str.user_id]["warns"] = warns
        else:
            self.data["users_info"][user_id] = self._create_user_profile()
            self.data["users_info"][user_id]["warns"] = warns

    def get_warns(self, user_id: int) -> Optional[int]:
        self._get_data()
        if str(user_id) in self.data["users_info"]:
            return self.data["users_info"][str(user_id)]["warns"]
        return None

if __name__ == "__main__":
    db = DBManager(DB_FILENAME)