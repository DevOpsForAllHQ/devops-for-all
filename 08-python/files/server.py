class Server:
    """One server we look after."""

    def __init__(self, name, port):
        self.name = name
        self.port = port

    def address(self):
        return f"{self.name}:{self.port}"


web = Server("web-1", 8080)
db = Server("db-1", 5432)
print(web.address())
print(db.address())
print(web.name)
