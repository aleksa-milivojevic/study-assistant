from ollama import chat
import sys
import pymupdf4llm
import subprocess
import os

# def get_temperature(city: str) -> str:
#     """Get the current temperature for a city

#     Args:
#         city: The name of the city

#     Returns:
#         The current temperature for the city
#     """
#     temps = {
#         "New York": "22°C",
#         "London": "15°C",
#         "Tokyo": "18°C",
#     }
#     return temps.get(city, "Unknown")

# def stream_result(stream: Iterator[ChatResponse], messages):
#     print('\n\nHere is my answer:\n', end='', flush=True)
#     content = ''
#     for chunk in stream:
#             print(chunk.message.content, end='', flush=True)
#             content += chunk.message.content
#             if chunk.message.tool_calls:
#                 call=response.message.tool_calls[0]
#                 result=get_temperature(**call.function.arguments)
#                 messages.append({'role': 'tool', 'tool_name': call.function.name, 'content': str(result)})
#                 response = chat(
#                     model='qwen3.5:0.8b',
#                     messages=messages,
#                     tools=[get_temperature],
#                     think=True,
#                     stream=True,
#                 )
#     print('\n')
#     messages.append({'role': 'assistant', 'content': content})

def stream_result(stream: Iterator[ChatResponse], messages):
    content = ""
    for chunk in stream:
        print(chunk.message.content, end='', flush=True)
        content += chunk.message.content
    print("\n")
    messages.append({'role': 'assistant', 'content': content})
        

def convert_pptx_to_pdf(input_path: str):
    slash = input_path.rfind('/')
    output_dir = input_path[:slash + 1]
    file_name = ""
    if (input_path.endswith((".pptx", ".docx"))):
        file_name = input_path[:-5]
    elif (input_path.endswith((".ppt", ".doc"))):
        file_name = input_path[:-4]
    ouput_path = file_name + ".pdf"
    if not os.path.exists(output_dir):
        os.makedirs(output_dir)

    command = [
        'libreoffice',
        '--headless',
        '--convert-to',
        'pdf',
        '--outdir',
        output_dir,
        input_path
    ]
    subprocess.run(command, check=True)
    return ouput_path

def main():
    messages=[{'role': 'system', 'content': "You are a teaching assistant. Extract usefull information from given markdown. Your output should be in bulletpoints"}]
    
    if (sys.argv[1].endswith((".ppt", ".pptx", ".docx", ".doc"))):
        md = pymupdf4llm.to_markdown(convert_pptx_to_pdf(sys.argv[1]))
    else:
        md = pymupdf4llm.to_markdown(sys.argv[1])
    messages.append({'role': 'user', 'content': md})
    response = chat(
        model='qwen3.5:0.8b',
        messages=messages,
        # tools=[get_temperature],
        think=False,
        stream=False,
    )
    #stream_result(response, messages)
    messages.append({'role': response.message.role, 'content': response.message.content})
    print(response.message.content)
    
    messages.append({'role': 'system', 'content': "As a teaching assistant, ask a qustion based on the extracted information you have given."})
    print("\n\nQuestion:\n")
    response = chat(
        model='qwen3.5:0.8b',
        messages=messages,
        # tools=[get_temperature],
        think=False,
        stream=True,
    )
    stream_result(response, messages)
    #messages.append({'role': response.message.role, 'content': response.message.content})
    #print(response.message.content)
    messages.append({'role': 'system', 'content': "Is following text the correct answer to the question you have asked? Answer with yes or with no and a correct answer."})
    prompt=input("Your answer:\n>> ")
    while prompt != "quit":
        messages.append({'role': 'user', 'content': prompt})
        response = chat(
            model='qwen3.5:0.8b',
            messages=messages,
            # tools=[get_temperature],
            think=False,
            stream=True,
        )
        stream_result(response, messages)
        #messages.append({'role': response.message.role, 'content': response.message.content})
        #print(response.message.context)

        messages.append({'role': 'system', 'content': "Ask another question based on extracted information"})
        print("\n\nQuestion:\n")
        response = chat(
            model='qwen3.5:0.8b',
            messages=messages,
            # tools=[get_temperature],
            think=False,
            stream=True,
        )
        stream_result(response, messages)
        #print(response.message.context)
        messages.append({'role': 'system', 'content': "Is following text the correct answer to the question you have asked? Answer with yes or with no and a correct answer."})
        prompt=input("Your answer:\n>> ") 
        
        # while response.message.tool_calls:
        #     call=response.message.tool_calls[0]
        #     if (call.function.name == "get_temperature"):
        #         result=get_temperature(**call.function.arguments)
        #     messages.append({'role': 'tool', 'tool_name': call.function.name, 'content': str(result)})
        #     #print('Tool call:\n', call.function.name, call.function.arguments, " -> ", str(result))

        #     response = chat(
        #         model='qwen3.5:0.8b',
        #         messages=messages,
        #         # tools=[get_temperature],
        #         think=True,
        #         stream=False,
        #     )
        #     messages.append({'role': response.message.role, 'content': response.message.content})


        # print('Here is my answer:\n', response.message.content)
        


if __name__ == "__main__":
    main()
