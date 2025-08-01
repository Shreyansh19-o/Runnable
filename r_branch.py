from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser
from langchain_core.runnables import RunnablePassthrough, RunnableLambda, RunnableSequence ,RunnableParallel,RunnableBranch
from dotenv import load_dotenv
load_dotenv()

def word_counter(text):
    return len(text.split())

runnable_WordCounter = RunnableLambda(word_counter)


prompt1=PromptTemplate(
    template='Write a detailed report on  {topic}',
    input_variables=['topic']
)

prompt2=PromptTemplate(
    template='Summarize the report \n {text}',
    input_variables=['text']
)


model=ChatGoogleGenerativeAI(model='gemini-2.0-flash')

parser =StrOutputParser() 

report_gen_chain = prompt1 | model | parser
branch_chain= RunnableBranch(
    (lambda x:len(x.split())>100, prompt2 | model | parser),
    RunnablePassthrough
   )

final_chain = report_gen_chain | branch_chain
result = final_chain.invoke({'topic': 'Artificial Intelligence'})
final_result = '''{}\n'''.format(result)
print(final_result)  # This will print the report or its summary based on the word count