import sys
from website import copy_paste_directory_contents
from generate_page import generate_pages_recursive

dir_path_static = "./static"
dir_path_public = "./docs"


def main():
    basepath = sys.argv[1] if len(sys.argv) > 1 else "/"
    copy_paste_directory_contents(dir_path_static, dir_path_public)
    generate_pages_recursive("content", "template.html", "docs", basepath)


if __name__ == "__main__":
    main()
