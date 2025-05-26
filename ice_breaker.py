from langchain_core.output_parsers import StrOutputParser
from langchain_core.prompts import PromptTemplate
from langchain_anthropic import ChatAnthropic
from langchain_ollama import ChatOllama
from output_parsers import summary_parser
from third_parties.linkedin import scrape_linkedin_profile

words = """10"""
linkedin_data = scrape_linkedin_profile("https://www.linkedin.com/in/yahyasbini/")

llm = ChatAnthropic(temperature=1,model="claude-3-haiku-20240307")
#llm = ChatOllama(temperature=1,model="llama2:7b")
prompt_template = """
    summarize this LinkedIn information: {information} into 10 words only.
    here is a format instructions {format_instructions}
"""

prompt = PromptTemplate(
    input_variables=["information","words"] ,template=prompt_template,partial_variables={"format_instructions":summary_parser.get_format_instructions()}
    #get_format_instructions :A method which returns a string containing instructions for how the output of a language model should be formatted
    #you might ask youself that we already have defined the scheme ,so why to use get_format_instructions ... the answer is that get_format_instructions will do more cleaning and formattting to the preferred the output
)

#chain = prompt | llm | StrOutputParser()
#chaining the prompt to llm
chain = prompt | llm | summary_parser

print(chain)
res = chain.invoke(input={"information": linkedin_data,"words": words})
print(res)