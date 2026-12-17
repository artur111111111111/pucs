from pathlib import Path
import sys


def function(source, file_path):
  file_name = file_path.split('/')[1]
  checks = open(file_path, 'r').readlines()
  for check in checks:
    if check in source:
      print(file_name, check)


source = open(sys.argv[1], 'r').read()


if __name__ == '__main__':
  for file_path in Path("lists").iterdir():
    if file_path.is_file():
      function(source, file_path)
