from textnode import TextType, TextNode


def split_nodes_delimiter(old_nodes, delimiter, text_type):
    result = []
    for n in old_nodes:
        if n.text_type != TextType.TEXT:
            result.append(n)
            continue
        part = n.text.split(delimiter)
        for i in range(len(part)):
            if i % 2 != 0:
                new_node = TextNode(part[i], text_type)
                result.extend(new_node)
            else:
                new_node = TextNode(part[i], TextType.TEXT)
