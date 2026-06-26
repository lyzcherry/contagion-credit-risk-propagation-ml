from src.data_generator import generate_data

def test_data():
    df, G = generate_data(50)
    assert len(df) == 50
