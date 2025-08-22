import json

with open('哈哈哈.txt', 'w', encoding='utf-8') as f:
    f.write('我是哈哈哈先生')

with open('prompts.json', 'r', encoding='utf-8') as f:
    result = json.load(f)

print(result)