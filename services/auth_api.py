from services.base_api import BaseClient

class AuthClient(BaseClient):
    def register(self, username, password, email=None, full_name=None):
        payload = {
            "username": username,
            "password": password,
            "email": email or f"{username}@test.com",
            "full_name": full_name or f"Test User {username}"
        }
        return self.post("/register", json=payload)

    def login(self, username, password):
        payload = {
            "username": username,
            "password": password
        }
        return self.post("/login", json=payload)

    def get_me(self, token):
        headers = {"Authorization": f"Bearer {token}"}
        return self.get("/users/me", headers=headers)




