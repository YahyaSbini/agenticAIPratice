import os
from dotenv import load_dotenv
from langchain_core.prompts import PromptTemplate
from tools.tools import get_linkedin_url_tavily

load_dotenv()
from langchain_anthropic import ChatAnthropic
from langchain_core.tools import Tool
from langchain.agents import(
    create_react_agent,
    AgentExecutor
)
from langchain import hub

#name here refers to the "name_of_person"
def lookup(name: str) -> str:
        llm = ChatAnthropic(
            temperature = 0,
            model_name="claude-3-haiku-20240307",
        )
        template = """
        Find the Linked account of {name} ..... Show only the linkedin URL!
        """
        prompt = PromptTemplate(
            template = template,input_variables=["name"]
        )

        tools_for_agent = [
            Tool(
                name = "Crawl LinkedIn accounts information",
                func = get_linkedin_url_tavily,
                description = "Usfull to get the LinkedIn page URL",
            )
        ]

        react_prompt = hub.pull("hwchase17/react")
        agent = create_react_agent(llm=llm,tools=tools_for_agent,prompt=react_prompt)
        agent_executor = AgentExecutor(agent=agent,tools=tools_for_agent,verbose=True,handle_parsing_errors=True)
        result = agent_executor.invoke(
            input={"input":prompt.format_prompt(name=name)}
        )
        linkedIn_url = result["output"]
        return linkedIn_url



if __name__ == "__main__":
    linked_url = lookup(name ="Yahya Sbini")
    print(linked_url)


