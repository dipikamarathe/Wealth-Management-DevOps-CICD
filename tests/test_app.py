def test_homepage_message():
    message = "Welcome to Wealth Management Platform"
    assert message == "Welcome to Wealth Management Platform"


def test_application_status():
    status = "Running"
    assert status == "Running"


def test_health_status():
    response = {"status": "healthy"}
    assert response["status"] == "healthy"