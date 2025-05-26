from typing import List,Dict ,Any
from langchain_core.output_parsers import PydanticOutputParser
from pydantic import BaseModel,Field #Pydantic for data formatting and validation

class Summary(BaseModel): #we are defining the scheme that we need
    summary: str = Field(description="The summary of the model")
    facts: List[str] = Field(description="The facts of the model")

    def to_dict(self) -> Dict[str, Any]:
        return {"summary": self.summary, "facts": self.facts}

#1: Pydantic is going to format Linkedin Data (JSON) then pass it to



summary_parser = PydanticOutputParser(pydantic_object=Summary)
#PydanticOutputParser: converts data that came for LLM into pydantic mode structure
#Output parsers are classes that help structure language model responses.

#the summary: we have created a prefered output scheme (Pydantic Model) -> pass it into prompt -> another format layer by PydanticOutputParser