from block_markdown import markdown_to_html_node
import os
from pathlib import Path


def extract_title(markdown):
    for line in markdown.splitlines():
        if line.startswith("# "):
            return line[2:].strip()
    raise Exception("No header found")


def generate_page(from_path, template_path, dest_path, basepath):
    print(
        f"Generating page from {from_path} to {dest_path} using {template_path}, basepath={basepath}"
    )
    with open(from_path) as file:
        from_path_content = file.read()
        from_html_node = markdown_to_html_node(from_path_content)
        from_html_string = from_html_node.to_html()
        title_page = extract_title(from_path_content)

    with open(template_path) as file:
        template = file.read()
        final = (
            template.replace("{{ Title }}", title_page)
            .replace("{{ Content }}", from_html_string)
            .replace('href="/', f'href="{basepath}')
            .replace('src="/', f'src="{basepath}')
        )
    directory = os.path.dirname(dest_path)
    if not os.path.exists(directory):
        os.makedirs(directory)

    with open(dest_path, "w") as file:
        file.write(final)


def generate_pages_recursive(dir_path_content, template_path, dest_dir_path, basepath):
    for entry in os.listdir(dir_path_content):
        content_path = Path(dir_path_content) / entry
        dest_path = Path(dest_dir_path) / entry

        if content_path.is_file() and content_path.suffix == ".md":
            dest_html = dest_path.with_suffix(".html")
            generate_page(content_path, template_path, dest_html, basepath)
        elif content_path.is_dir():
            generate_pages_recursive(content_path, template_path, dest_path, basepath)
