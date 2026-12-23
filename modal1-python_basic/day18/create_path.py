from pathlib import Path

path=Path(__file__).parent

print(path)

new_path=path/"data"
new_path.mkdir(exist_ok=True)

file_path=new_path / 'application.txt'
print(file_path)