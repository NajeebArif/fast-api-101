import datetime
import pytest
from fastapi.encoders import jsonable_encoder
import json

@pytest.fixture
def data():
    now = datetime.datetime.now()
    print(f"\nfixture called - returning data {now}")
    return now

def test_json_dump(data):
    with pytest.raises(Exception):
        _ = json.dumps(data)

def test_json_encoder(data):
    out = jsonable_encoder(data)
    assert out
    json_out = json.dumps(out)
    assert json_out