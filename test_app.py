from app import app

def test_hello():
    client = app.test_client()
    response = client.get("/")
    assert response.data.decode("utf-8") == "Hola Mundo desde DevOps 🚀"
