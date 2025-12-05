class Session:
    token = None
    role = None
    user = None
    cart = []   # LIST OF {"book_id": ..., "type": ...}
    
    def clear(self):
        self.token = None
        self.role = None
        self.cart = []

session = Session() 