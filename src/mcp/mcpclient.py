import sys,os
from pathlib import Path
sys.path.append(str(Path(__file__).parent.parent.parent))
from mcp import ClientSession,StdioServerParameters


from groq import Groq
from mcp.client.stdio import stdio_client
import sys
import asyncio,json

from src.backend.logger import get_logger
from src.backend.config import KEYS

GROQ_API_KEY = KEYS["GROQ_API_KEY"]

log = get_logger(__name__)
client =  Groq(api_key=GROQ_API_KEY)
async def get_tools():
    try:
        params = StdioServerParameters(command=sys.executable,args=["mcpserver.py"])
        async with stdio_client(params) as (reader,writer):
            async with ClientSession(reader,writer) as session:
                await session.initialize()
                resp = await session.list_tools()
                return resp.tools
    except Exception as e:
        print(str(e))

async def get_users():
    try:
        log.info("Client started")
        params = StdioServerParameters(command=sys.executable,args=["mcpserver.py"])
        async with stdio_client(params) as (reader,writer):
            async with ClientSession(reader,writer) as session:
                await session.initialize()
                log.info("Session with server started")
                resp = await session.call_tool("get_users",arguments={})
                log.info("Tool Call Success")
                log.info({
                    "Tool Result" :f"{resp.content[0].text}"}
                )
                return resp.content
    except Exception as e:
        log.error(f"Error in client : {str(e)}")


async def insert_users():
    try:
        log.info("Client started")
        params = StdioServerParameters(command=sys.executable,args=["mcpserver.py"])
        async with stdio_client(params) as (reader,writer):
            async with ClientSession(reader,writer) as session:
                await session.initialize()
                response = await session.call_tool("insert_users",arguments={"name":"adav","email":"adav@gmail.com"})
                log.info("tool Call success")
                return response.content
    except Exception as e:
        log.error(f"Error in adding new user CLIENT {str(e)}")

async def call_mcp_tools(tool_name,arguments):
    log.info("CLIENT STARTED")
    params = StdioServerParameters(command=sys.executable,args=["mcpserver.py"])
    async with stdio_client(params) as (reader,writer):
        async with ClientSession(reader,writer) as session:
            await session.initialize()
            log.info("TOOL CALL INITIATED")
            response = await session.call_tool(tool_name,arguments)
            log.info("TOOL CALL SUCCESS")
            return response

async def call_llm():
    log.info("--------STARTED--------")
    tools = await get_tools()
    available_tools = [
                    {
                        "type":"function",
                        "function":
                        {
                            "name":i.name,
                            "description":i.description or "",
                            "parameters":i.input_schema
                        }
                    }
                for i in tools]
    log.info("TOOLS COLLECTED")
    messages = [
        {"role":"system","content":"You are Agent who has access to the MCP tools to read and add the users to the users table."},
        # {"role":"user","content":"Add a user to the users table where name is lily and email is lily@gmail.com"}
        {"role":"user","content":"Extract all the users from the users table"}
        ]
    while True:
        response = client.chat.completions.create(
            model="openai/gpt-oss-120b",
            messages=messages,
            tools=available_tools,
            tool_choice="auto"
        )
        assistant_message = response.choices[0].message
        messages.append(assistant_message.model_dump(exclude_none=True))
        log.info("INITIAL RESPOSNSE GENERATED......")
        if not assistant_message.tool_calls:
            log.info("PROCESS EXITED WITH SINGLE RESPONSE")
            print(f"Assistant : {assistant_message.content}")
            break

        for tool in assistant_message.tool_calls:
                log.info("TOOL CALL INITIATED BY LLM....")
                tool_name = tool.function.name
                tool_arguments = tool.function.arguments
                tool_arguments = json.loads(tool_arguments)
                log.info("CALLING MCP TOOLS")
                log.info(f"Tool calling : {tool.function.name}")
                tool_response = await call_mcp_tools(tool_name,tool_arguments)
                tool_result = "\n".join(
                    item.text
                    for item in tool_response.content
                    if hasattr(item,"text")
                )
                log.info(f"Tool Result : {tool_result}")
                log.info("MCP SUCCESS")
                messages.append(
                    {
                        "role":"tool",
                        "tool_call_id":tool.id,
                        "content":tool_result
                    }
                )     
    log.info("------ENDED------")
asyncio.run(call_llm())