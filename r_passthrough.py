from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser
from langchain_core.runnables import RunnablePassthrough, RunnableLambda, RunnableSequence ,RunnableParallel
from dotenv import load_dotenv
load_dotenv()

prompt=PromptTemplate(
    template='Write a joke about {topic}',
    input_variables=['topic']
)

model=ChatGoogleGenerativeAI(model='gemini-2.0-flash')

parser =StrOutputParser()

prompt2=PromptTemplate(
    template='Explain the text \n {text}',
    input_variables=['text']
)

joke_chain=RunnableSequence(prompt, model, parser)

parallel_chain=RunnableParallel(
    {'joke': RunnablePassthrough(),
     'explanation': RunnableSequence(prompt2, model, parser)}
)

final_chain=RunnableSequence(joke_chain, parallel_chain)
result=final_chain.invoke({'topic': 'football'})
print(result)