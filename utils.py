def create_a_tag(url: str, link_text: str) -> str:
    url = url.strip()
    link_text = link_text.strip()
    if url and link_text:
        return f'<a href="{url}" target="_self">{link_text}</a>'
    return ""