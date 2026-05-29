import shutil
import os


def copy_paste_directory_contents(src_path, dest_path):
    directory_exists = remove_contents_of_directory(dest_path)
    if not directory_exists:
        raise Exception("f{dest_path} is not a valid directory path")

    if not os.path.isdir(src_path):
        raise Exception("f{src_path} is not a valid directory path")

    copy_tree(src_path, dest_path)


def copy_tree(src, dst):
    if not os.path.exists(dst):
        os.mkdir(dst)
        print(f"making {dst} directory")
    for entry in os.listdir(src):
        from_path = os.path.join(src, entry)
        to_path = os.path.join(dst, entry)
        if os.path.isfile(from_path):
            shutil.copy(from_path, to_path)
            print(f"copying {from_path} to {to_path}")
        else:
            copy_tree(from_path, to_path)


def remove_contents_of_directory(path):
    if os.path.isdir(path):
        shutil.rmtree(path)
        os.makedirs(path)
        return True
    elif os.path.isfile(path):
        print(f"{path} is a file, not a directory")
        return False
    else:
        print(f"{path} does not exist, creaeting directory")
        os.makedirs(path)
        return True
