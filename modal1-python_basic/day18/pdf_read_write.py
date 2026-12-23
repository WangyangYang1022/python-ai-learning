with open('流程.pdf','rb') as file:
    content=file.read()
    print(type(content))
    print(len(content))

with open('copy.pdf','ab') as file:
    file.write(content)