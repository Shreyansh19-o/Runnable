from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser
from langchain_core.runnables import RunnablePassthrough, RunnableLambda, RunnableSequence ,RunnableParallel
from dotenv import load_dotenv
load_dotenv()

prompt=PromptTemplate(
    template="write a twitter post about {topic}",
    input_variables=['topic']
)

model=ChatGoogleGenerativeAI(model='gemini-2.0-flash' , max_tokens=200)

parser =StrOutputParser()

prompt2=PromptTemplate(
    template="write a linkdin post about {topic}",
    input_variables=['topic']
)

parallel_chain=RunnableParallel(
    {'twitter': RunnableSequence(prompt, model, parser),
     'linkedin': RunnableSequence(prompt2, model, parser)}
)

result=parallel_chain.invoke({'topic': 'football'})
print(result)