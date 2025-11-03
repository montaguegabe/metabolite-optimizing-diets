import os

def test_cwd():
    assert not os.getcwd().endswith("tests")
    assert os.path.isfile("vmh.py")
