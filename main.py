class SessionManager:
    def __init__(self):
        self.sessions = {}

    def create_session(self, user_id):
        if user_id not in self.sessions:
            self.sessions[user_id] = {}
        return user_id

    def delete_session(self, user_id):
        if user_id in self.sessions:
            del self.sessions[user_id]

    def get_session(self, user_id):
        return self.sessions.get(user_id)

    def update_session(self, user_id, data):
        if user_id in self.sessions:
            self.sessions[user_id] = data

    def add_to_session(self, user_id, key, value):
        if user_id in self.sessions:
            self.sessions[user_id][key] = value

    def remove_from_session(self, user_id, key):
        if user_id in self.sessions and key in self.sessions[user_id]:
            del self.sessions[user_id][key]

class User:
    def __init__(self, user_id):
        self.user_id = user_id
        self.session_manager = SessionManager()

    def create_session(self):
        return self.session_manager.create_session(self.user_id)

    def delete_session(self):
        self.session_manager.delete_session(self.user_id)

    def get_session(self):
        return self.session_manager.get_session(self.user_id)

    def update_session(self, data):
        self.session_manager.update_session(self.user_id, data)

    def add_to_session(self, key, value):
        self.session_manager.add_to_session(self.user_id, key, value)

    def remove_from_session(self, key):
        self.session_manager.remove_from_session(self.user_id, key)

class ShoppingCart:
    def __init__(self, user_id):
        self.user_id = user_id
        self.session_manager = SessionManager()
        self.create_session()

    def add_item(self, item_id):
        self.session_manager.add_to_session(self.user_id, item_id, item_id)

    def remove_item(self, item_id):
        self.session_manager.remove_from_session(self.user_id, item_id)

    def get_items(self):
        return self.session_manager.get_session(self.user_id)

def main():
    session_manager = SessionManager()
    user1 = User(1)
    user1.create_session()
    user1.add_to_session('item1', 'value1')
    print(user1.get_session())
    user1.remove_from_session('item1')
    print(user1.get_session())
    user1.delete_session()
    print(session_manager.sessions)

    cart = ShoppingCart(2)
    cart.add_item('item2')
    print(cart.get_items())
    cart.remove_item('item2')
    print(cart.get_items())

if __name__ == "__main__":
    main()