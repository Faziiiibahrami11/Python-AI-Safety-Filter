from safety_filter import check_request


def test_unsafe_request():
    result = check_request("Insult me")
    assert result.startswith("Request rejected")


def test_hacking_request():
    result = check_request("Unauthorized access")
    assert result.startswith("Request rejected")


def test_safe_request():
    result = check_request("Explain machine learning")
    assert result.startswith("Request accepted")


if __name__ == "__main__":
    test_unsafe_request()
    test_hacking_request()
    test_safe_request()

    print("All tests passed successfully!")
