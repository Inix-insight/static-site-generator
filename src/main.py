from textnode import TextNode, TextType

def main():
    test = TextNode("This is some text", TextType.LINK , "https://www.boot.dev")
    print(test)

main()