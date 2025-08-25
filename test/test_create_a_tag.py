from utils import create_a_tag

def test_create_a_tag():
    assert create_a_tag("https://example.com", "リンク") == '<a href="https://example.com" target="_self">リンク</a>'
    assert create_a_tag("", "リンク") == ""
    assert create_a_tag("https://example.com", "") == ""
    assert create_a_tag("", "") == ""

def test_create_a_tag_abnormal():
    # Noneを渡した場合
    assert create_a_tag(None, "リンク") == ""
    assert create_a_tag("https://example.com", None) == ""
    assert create_a_tag(None, None) == ""

    # 空白だけ渡した場合
    assert create_a_tag("   ", "リンク") == ""
    assert create_a_tag("https://example.com", "   ") == ""
    assert create_a_tag("   ", "   ") == ""

    # 数値や型違いを渡した場合
    assert create_a_tag(123, "リンク") == ""
    assert create_a_tag("https://example.com", 456) == ""
    assert create_a_tag(123, 456) == ""