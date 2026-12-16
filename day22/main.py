class File:
    def __init__(self,name,path):
        print(name,path)
        self.name=name
        self.path=path

    def validate(self):
        return False


class PdfFile(File):
    def __init__(self,name,path,size):
        super().__init__(name,path)
        self.size=size

    def validate(self):
        if self.name.lower().endswith('pdf'):
            return True
        else:
            return False

pdf_file=PdfFile('a.pdf','base/data',1024)
print(pdf_file.validate())