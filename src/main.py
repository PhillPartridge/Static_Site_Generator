from textnode import TextNode, TextType
from website import copy_paste_directory_contents
from generate_page import generate_pages_recursive

dir_path_static = "./static"
dir_path_public = "./public"


def main():
    copy_paste_directory_contents(dir_path_static, dir_path_public)
    generate_pages_recursive("content", "template.html", "public")


if __name__ == "__main__":
    main()
