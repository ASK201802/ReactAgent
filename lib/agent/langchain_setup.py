from dotenv import load_dotenv
from os import getenv

from langchain.chat_models.base import _ConfigurableModel
from langchain_core.messages import ToolMessage
from lib.tools_lib.tools_component import get_products_price, get_products_price_with_discount
from langchain.chat_models import init_chat_model
from langsmith import traceable

load_dotenv()
MAX_ITERATIONS = 10

class LangchainSetup:
    """Manages the LangChain agent setup including LLM initialization, tool binding, and the agent loop."""

    def __init__(self):
        """Initialize the LangchainSetup with available tools and a tools lookup dictionary."""
        self.tools = [get_products_price, get_products_price_with_discount]
        self.tools_dictionary= {t.name: t for t in self.tools}

    def set_chat_llm(self)->_ConfigurableModel:
        """Initialize and return the chat LLM using environment configuration.

        Returns:
            _ConfigurableModel: The configured chat model instance.
        """
        return init_chat_model(
            model=getenv("LANG_CHAIN_LLM_MODEL"),
            temperature=getenv("TEMPERATURE"),
        )

    def bind_llm_tools(self, chat_llm:_ConfigurableModel) :
        """Bind the available tools to the chat LLM.

        Args:
            chat_llm (_ConfigurableModel): The chat model to bind tools to.

        Returns:
            The LLM with tools bound for function calling.
        """
        return chat_llm.bind_tools(self.tools)
    
    @traceable(name="Langchain Agent Loop")
    def run_agent(self, messages):
        """Run the agent loop: invoke the LLM, execute tool calls, and iterate until a final answer or max iterations.

        Args:
            messages (list): The conversation messages including system prompt and user query.

        Returns:
            str: The final text response from the agent.

        Raises:
            Exception: If LLM setup fails or max iterations are reached without a final answer.
        """
        print(f"[DEBUG] Starting run_agent with {len(messages)} messages")
        try:
            chat_llm = self.set_chat_llm()
            llm_tools = self.bind_llm_tools(chat_llm)
            print(f"[DEBUG] LLM and tools initialized successfully")
        except Exception as e:
            print(f"[DEBUG] Error during LLM setup: {e}")
            raise Exception(f"Error setting chat llm: {e}")
        for  iteration in range(1,MAX_ITERATIONS+1):
            print(f"\n[DEBUG] === Iteration {iteration}/{MAX_ITERATIONS} ===")
            ai_message = llm_tools.invoke(messages)
            print(f"[DEBUG] AI response received. Tool calls: {len(ai_message.tool_calls)}")
            if not ai_message.tool_calls:
                print(f"[DEBUG] No tool calls, returning final answer")
                return ai_message.content
            messages.append(ai_message)
            for tool_call in ai_message.tool_calls:
                tool_name = tool_call["name"]
                tool_args = tool_call.get("args", {})
                tool_call_id = tool_call["id"]
                print(f"[DEBUG] Tool call: {tool_name} | Args: {tool_args} | ID: {tool_call_id}")

                tool_to_use = self.tools_dictionary.get(tool_name)
                if tool_to_use is None:
                    print(f"[DEBUG] Tool '{tool_name}' not found in tools dictionary")
                    raise Exception(f"Tool {tool_name} not found")
                observation = tool_to_use.invoke(tool_args)
                print(f"[DEBUG] Tool result: {observation}")
                messages.append(ToolMessage(content=str(observation), tool_call_id=tool_call_id))
        
        print(f"[DEBUG] Max iterations reached")
        raise Exception("Max iterations reached")

            
            

            

        
        