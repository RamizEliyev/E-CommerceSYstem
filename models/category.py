class Category:

    def __init__(self, id, name, description):
        self.id = id
        self.name = name
        self.description = description

    def update_name(self, new_name):
        self.name = new_name

    def to_dict(self):
        return {
            "id": self.id,
            "name": self.name,
            "description": self.description
        }
