import pytest
from django.contrib.auth import get_user_model
from django.urls import reverse

User = get_user_model()


@pytest.fixture
def user(db):
	user = User.objects.create_user(
		username="abc123new",
		email="qwertt@gmail.com",
		password="1234567!",
	)
	return user


@pytest.mark.django_db
def test_signup_view(client):
	response = client.post(
		reverse("signup"), {
		"username": "abc123new",
		"email": "qwertt@gmail.com",
		"password1": "1234567!",
		"password2": "1234567!"
		}
	)
	assert response.status_code == 302
	assert response.url == "/"
	assert User.objects.filter(username="abc123new").exists()

@pytest.mark.django_db
def test_login_view(client, user):
	response = client.post(
		reverse("login"), {
		"username": "abc123new",
		"password": "1234567!"
		}
	)
	assert response.status_code == 302
	assert response.url == "/"
	assert response.wsgi_request.user.username == user.username
	assert response.wsgi_request.user.is_authenticated