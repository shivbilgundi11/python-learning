string = "hello world python"
output = string.split()
output.reverse()
result = ''
for x in output:
    result += x + ' '

print(string[::-1])
