from pathlib import Path
import sys

class file:
  pass
class pucs:
  def print_matching_checks(source, file_path):
    checks = open(file_path, 'r').readlines()
    for check in checks:
      if check in source:
        print(f'[{file_path.name}]: {check}')


source = open(sys.argv[1], 'r').read()


if __name__ == '__main__':
  for file_path in Path("lists").iterdir():
    if file_path.is_file():
      pucs.print_matching_checks(source, file_path)
