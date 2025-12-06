from faker import Faker

fake = Faker()


class TestAuth:

    def test_register_and_login_user_successfully(self, auth_client):
        username = fake.user_name()
        email = fake.email()
        full_name = fake.name()
        password = fake.password()

        response = auth_client.register(username, password, email, full_name)
        assert response.status_code == 201

        data = response.json()
        assert data["username"] == username
        assert data["email"] == email
        assert data["full_name"] == full_name
        assert len(data["wallets"]) == 2
        assert data['monthly_limit'] == 1000.0
        assert data['savings_balance'] == 0.0
        assert data['avatar'] is None

        response = auth_client.login(username, password)
        assert response.status_code == 200

        data = response.json()
        assert "access_token" in data
        assert data["token_type"] == "bearer"
        assert data["username"] == username


    def test_get_me_profile(self, reg_new_user, auth_client):
        user_info = reg_new_user

        response = auth_client.get_me(user_info['access_token'])
        assert response.status_code == 200

        data = response.json()
        assert data["username"] == user_info['username']
        assert data["email"] == user_info['email']
        assert data["full_name"] == user_info['full_name']
        assert len(data["wallets"]) == 2
        assert data['monthly_limit'] == 1000.0
        assert data['savings_balance'] == 0.0
        assert data['avatar'] is None