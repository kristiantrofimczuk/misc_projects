import json

class Storage:
    def __init__(self, path, default_data):
        directory = path.parent
        directory.mkdir(parents=True, exist_ok=True)

        self.path = path

        if not path.exists():
            self.data = default_data
            self.save()
            return
        
        self.load()

    def load(self):
        with self.path.open("r") as f:
            self.data = json.loads(f.read())

    def save(self):
        with self.path.open("w") as f:
            f.write(json.dumps(self.data))
