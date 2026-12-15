from pathlib import Path

BASE_Path=Path('__file__').resolve().parent
DATA_Path=BASE_Path / 'data_day19'

DATA_Path.mkdir(parents=True,exist_ok=True)

JSON_File=DATA_Path / 'application.json'


