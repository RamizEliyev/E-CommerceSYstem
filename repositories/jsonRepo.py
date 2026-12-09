import json
from pathlib import Path


class JsonRepository:

    def __init__(self, file_path):

        self.file_path = Path(file_path)

        self.file_path.parent.mkdir(parents=True, exist_ok=True)

        if not self.file_path.exists():
            self.file_path.touch()

    def read(self):

        with open(self.file_path, "r", encoding="utf-8") as file:

            content = file.read()

            if not content.strip():
                return []

            try:
                data = json.loads(content)

                if not isinstance(data, list):
                    raise ValueError("JSON məlumati siyahi formatinda olmalidir!")

                return data

            except json.JSONDecodeError:
                raise ValueError("JSON faylinda məlumat formati yanlişdir!")

    def write(self, data):

        with open(self.file_path, "w", encoding="utf-8") as file:
            json.dump(data, file, indent=4, ensure_ascii=False)

    def get_all(self):
        return self.read()

    def get_by_id(self, id):

        data = self.read()

        for item in data:
            if str(item.get("id")) == str(id):
                return item

        return None

    def add(self, data):

        items = self.read()
        items.append(data)

        self.write(items)

    def update(self, id, new_data):

        items = self.read()

        for item in items:

            if str(item.get("id")) == str(id):

                item.update(new_data)
                self.write(items)

                return True

        return False

    def delete(self, id):

        items = self.read()

        for item in items:

            if str(item.get("id")) == str(id):

                items.remove(item)
                self.write(items)

                return True

        return False
