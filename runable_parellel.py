from langchain_huggingface import ChatHuggingFace, HuggingFaceEndpoint
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser
from langchain_core.runnables import RunnableSequence, RunnableParallel
from dotenv import load_dotenv

load_dotenv()

llm = HuggingFaceEndpoint(
    repo_id="deepseek-ai/DeepSeek-V3.2",
    task="text-generation"
)

prompt1 = PromptTemplate(
    template=('Generate a tweet about {topic}'),
    input_variables=['topic']
)

prompt2 = PromptTemplate(
    template=(
        "Write a professional LinkedIn post about {topic}.\n"
        "Do NOT explain your reasoning.\n"
        "Return only the post content."
    ),
    input_variables=['topic']
)


model = ChatHuggingFace(llm=llm)

parser = StrOutputParser()

parallel_chain = RunnableParallel({
    'tweet': RunnableSequence(prompt1, model, parser),
    'linkedin': RunnableSequence(prompt2, model, parser)
})

result = parallel_chain.invoke({'topic':'Cyber security'})

print(result['tweet'])
print(f'\n' )
print(result['linkedin'])
