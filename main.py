import codecs
import re


def delete_html_tags(html_file, resilt_file='cleaned.txt'):
    with open(html_file, 'r', encoding='utf-8') as file:
        html = file.read()

    cleaned = re.sub(r'<[^>]+>', '', html)

    lines = cleaned.splitlines()
    non_empty_lines = [line for line in lines if line.strip()]
    cleaned = '\n'.join(non_empty_lines)

    with open(resilt_file, 'w', encoding='utf-8') as file:
        file.write(cleaned)


delete_html_tags('draft.html')
