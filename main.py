
## Generate 3 files.
# for i in range(3):
#   with open(f'{i}.txt', 'w') as file:
#     file.write(f'I am {i}')

## Solution 1
# files = ['file1.txt', 'file2.txt']
#
# with open('merged.txt', 'w') as merged:
#     for filename in files:
#         with open(filename, 'r') as f:
#             merged.write(f.read() + '\n')
#
# print('Files merged successfully')
#


## Solution 2
import pathlib

files = list(pathlib.Path('.').glob('file*.txt'))

with open('merged.txt', 'w') as merged:
    for file in files:
        merged.write(file.read_text() + '\n')

print('Files merged successfully using pathlib!')
