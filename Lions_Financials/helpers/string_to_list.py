
import ast



header = '[1, 2, 3]'
def string_to_list(string):
    return ast.literal_eval(string)

result = string_to_list(header)
print(result)
print(type(result))