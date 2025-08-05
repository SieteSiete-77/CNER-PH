import os

# 定义文件夹路径
input_folder = 'model_use/all_entities/claude-3-7-sonnet-20250219'
output_folder = 'model_use/all_entities/claude-3-7-sonnet-20250219_cleaned'

# 如果输出文件夹不存在，则创建它
if not os.path.exists(output_folder):
    os.makedirs(output_folder)

# 获取输入文件夹中所有的txt文件
txt_files = [f for f in os.listdir(input_folder) if f.endswith('.txt')]
two_line_count = 0
# 遍历所有的txt文件
for txt_file in txt_files:
    input_path = os.path.join(input_folder, txt_file)
    output_path = os.path.join(output_folder, txt_file)

    # 读取文件内容
    with open(input_path, 'r', encoding='utf-8') as file:
        content = file.read()
        # lines = file.readlines()

    # # 如果文本有两行，则把第一行删掉
    # if len(lines) == 2:
    #     lines = lines[1:]
    # with open(output_path, 'w', encoding='utf-8') as file:
    #     file.writelines(lines)
    #
    #
    # with open(output_path, 'r', encoding='utf-8') as file:
    #     content = file.read()
    # 如果文本开头有“Output：”，就把它删掉
    if content.startswith('Output：'):
        content = content[len('Output：'):]
        # 输出修改过的文件名
        print(f'Modified file 1: {txt_file}')


    if content.startswith('Output: '):
        content = content[len('Output: '):]
        # 输出修改过的文件名
        print(f'Modified file 2: {txt_file}')

    if content.startswith('Output:'):
        content = content[len('Output:'):]
        # 输出修改过的文件名
        print(f'Modified file 3: {txt_file}')




    # 保存修改后的内容到输出文件夹
    with open(output_path, 'w', encoding='utf-8') as file:
        file.write(content)


