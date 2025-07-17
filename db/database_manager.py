import json, datetime
from typing_extensions import Optional
from config import DB_FILENAME



class DBManager:
    def __init__(self, filename: str):
        self.filename = filename
        try:
            self._get_data()
        except FileNotFoundError:
            with open(filename, "w", encoding="utf-8") as f:
                self.data = {"users_info": {}, "mikio_game": {}, "guild": {}}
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

    def _create_mikio_profile(self):
        return {"money": 0, "level": 1, "mining_cooldown": (datetime.datetime.now()-datetime.timedelta(hours=1)).isoformat()}

    @auto_save
    def set_warns(self, user_id: int, warns: int):
        user_id = str(user_id)
        if user_id in self.data["users_info"]:
            self.data["users_info"][user_id]["warns"] = warns
        else:
            self.data["users_info"][user_id] = self._create_user_profile()
            self.data["users_info"][user_id]["warns"] = warns

    def get_warns(self, user_id: int) -> Optional[int]:
        self._get_data()
        if str(user_id) in self.data["users_info"]:
            return self.data["users_info"][str(user_id)]["warns"]
        return None

    @auto_save
    def set_money(self, user_id: int, amount: int):
        user_id = str(user_id)
        if user_id in self.data['mikio_game']:
            self.data['mikio_game'][user_id]["money"] = amount
        else:
            self.data['mikio_game'][user_id] = self._create_mikio_profile()
            self.data['mikio_game'][user_id]["money"] = amount

    def get_money(self, user_id: int):
        self._get_data()
        if str(user_id) in self.data["mikio_game"]:
            return self.data["mikio_game"][str(user_id)]["money"]
        return None

    @auto_save
    def set_level(self, user_id: int, level: int):
        user_id = str(user_id)
        if user_id in self.data['mikio_game']:
            self.data['mikio_game'][user_id]["level"] = level
        else:
            self.data['mikio_game'][user_id] = self._create_mikio_profile()
            self.data['mikio_game'][user_id]["level"] = level

    def get_level(self, user_id: int):
        self._get_data()
        if str(user_id) in self.data["mikio_game"]:
            return self.data["mikio_game"][str(user_id)]["level"]
        return None

    @auto_save
    def set_cooldown(self, user_id: int, time: int):
        user_id = str(user_id)
        if user_id in self.data['mikio_game']:
            self.data['mikio_game'][user_id]["mining_cooldown"] = time
        else:
            self.data['mikio_game'][user_id] = self._create_mikio_profile()
            self.data['mikio_game'][user_id]["mining_cooldown"] = time

    def get_cooldown(self, user_id: int):
        self._get_data()
        if str(user_id) in self.data["mikio_game"]:
            return self.data["mikio_game"][str(user_id)]["mining_cooldown"]
        return None

    @auto_save
    def set_channel(self, guild_id: int, channel_id: int):
        self.data['guild'][str(guild_id)] = channel_id

    def get_channel(self, guild_id: int):
        self._get_data()
        return self.data["guild"].get(str(guild_id),None)



if __name__ == "__main__":
    db = DBManager(DB_FILENAME)
    db.set_channel(123, 500)
    print(db.get_channel(123))