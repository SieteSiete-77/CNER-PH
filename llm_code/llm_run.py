import pandas as pd
from openai import OpenAI
import os
input_file = '../prompt_300'  # 之前保存的输出文件路径
output_file = './all_entities/claude-3-7-sonnet-20250219/data-'  # 输出文件路径
OPENAI_API_KEY = ""
client = OpenAI(base_url="", api_key=)


# 读取TXT文件
with open(input_file, 'r', encoding='utf-8') as infile:
    lines = infile.readlines()

# 输出读取的内容
for idx, line in enumerate(lines):
    print(f"Line {idx + 1}: {line}")
    text_content = line
    chat_completion = client.chat.completions.create(
        temperature=0,
        messages=[
            {"role": "system",
             "content": "你是一个精通医学的标注者，你的任务是标注给定句子中的实体，实体类型有[drug,disorder,function,anatomy,test,measure,route,method,time_frequency,time_duration,time_date,time_point]"},
            {
                "role": "user",
                "content": text_content,
            }
        ],
        model="claude-3-7-sonnet-20250219",
        stream=False

    )
    data = chat_completion.choices[0].message.content
    # llm_result = get_completion(line)
    i = idx+1
    file_path = output_file+str(i)+'.txt'
    if not os.path.exists(file_path):
        # 如果文件不存在，创建文件和文件夹
        os.makedirs(os.path.dirname(file_path), exist_ok=True)
    with open(file_path, 'w', encoding='utf-8') as outfile:
        outfile.write(data)
