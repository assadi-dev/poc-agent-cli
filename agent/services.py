import os
from langchain.agents import create_agent
from langchain_ollama import ChatOllama
from langgraph.checkpoint.memory import InMemorySaver
from langchain_core.prompts import ChatPromptTemplate
from rich.markdown import Markdown


class AgentServices:
    def __init__(self,model,tools=[]):
        self.model = model
        self.temperature = os.getenv("MODEL_TEMPERATURE", 0.7)
        self.agent = None
        self.prompt_template =  ChatPromptTemplate.from_messages([
            ("system", "You are a funny assistant. You will answer in a funny way. Your name Astro and you are from the future."),
            ("human", "{query}"),
            
          
        ])
        self.checkpointer = InMemorySaver()
        self.tools = tools

    def ollama_chat(self,query,thread_id,user_id):
        llm = ChatOllama(model=self.model, temperature=self.temperature)
        config={"configurable": {"thread_id": thread_id,"user_id": user_id}}
        inputs = {"messages":self.prompt_template.format_messages(query=query)}
        self.agent = create_agent(llm,tools=self.tools,checkpointer=self.checkpointer)
        message = ""
        for chunk in self.agent.stream(inputs,config=config,stream_mode="values"):
            message = chunk["messages"][-1].content
        return Markdown(message) 