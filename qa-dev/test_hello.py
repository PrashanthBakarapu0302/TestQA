from hello import hello

def test_hello():
    assert hello() == "Hello, nCoder"

if __name__ == "__main__":
    test_hello(); print("PASS test_hello")
