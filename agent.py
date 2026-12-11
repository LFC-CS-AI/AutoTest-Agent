import json
from tools import analyze_speed, analyze_acceleration
import os
from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()

client = OpenAI(
    api_key=os.getenv("ZHIPU_API_KEY"),
    base_url="https://open.bigmodel.cn/api/paas/v4/"
)

tools = [
    {
        "type": "function",
        "function": {
            "name": "analyze_speed",
            "description": "分析vehicle.csv中的车辆速度和超速情况",
            "parameters": {
                "type": "object",
                "properties": {
                    "limit": {
                        "type": "number",
                        "description": "速度限制，单位为km/h"
                    }
                },
                "required": ["limit"]
            }
        }
    },
{
    "type": "function",
    "function": {
        "name": "analyze_acceleration",
        "description": "分析vehicle.csv中的加速度超限情况",
        "parameters": {
            "type": "object",
            "properties": {
                "limit": {
                    "type": "number",
                    "description": "加速度上限，单位为m/s²"
                }
            },
            "required": ["limit"]
        }
    }
}
]

question = input("请输入测试需求：")

messages = [
    {
        "role": "system",
        "content": (
            "你是车辆仿真测试分析助手。"
            "CSV记录的是同一辆车在不同时间的采样数据。"
            "overspeed_count表示超速采样点数量。"
            "overspeed_times表示超速采样时间。"
            "必须依据工具结果生成报告，不得编造数据。"
        )
    },
    {"role": "user", "content": question}
]

for step in range(5):

    response = client.chat.completions.create(
        model="glm-5.3-flash",
        messages=messages,
        tools=tools,
        tool_choice="auto"
    )

    message = response.choices[0].message

    if not message.tool_calls:
        print(message.content)
        break

    messages.append(message.model_dump(exclude_none=True))

    for tool_call in message.tool_calls:

        name = tool_call.function.name
        arguments = json.loads(tool_call.function.arguments)

        if name == "analyze_speed":
            result = analyze_speed("vehicle.csv", arguments["limit"])

        elif name == "analyze_acceleration":
            result = analyze_acceleration(
                "vehicle.csv", arguments["limit"]
            )

        else:
            result = {"error": "未知工具"}

        print("当前轮次：", step + 1)
        print("执行工具：", name)
        print("执行结果：", result)

        messages.append({
            "role": "tool",
            "content": json.dumps(result),
            "tool_call_id": tool_call.id
        })

else:
    print("达到最大执行轮次，任务尚未完成。")