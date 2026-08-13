from pathlib import Path


def test_static_assets_exist():
    assert Path("static/css/styles.css").exists()
    assert Path("static/js/main.js").exists()
    assert len(list(Path("static/images").glob("*.svg"))) == 5
