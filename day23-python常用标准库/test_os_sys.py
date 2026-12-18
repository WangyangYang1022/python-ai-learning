import os

import sys

from uuid import uuid4
print(os.getcwd())

environ_path=os.environ.get('path')
print(environ_path)
print(os.name)
print(sys.version)
print(sys.version_info)
print(sys.executable)

print(sys.argv)

uuid_str=uuid4()
print(uuid_str)
print(type(uuid_str))

uuid_str2=str(uuid4())
print(uuid_str2)
print(type(uuid_str2))

