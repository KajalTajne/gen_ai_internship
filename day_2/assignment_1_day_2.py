from langchain_openai import ChatOpenAI
from langchain_core.prompts import ChatPromptTemplate

# Connect to LM Studio local server
llm = ChatOpenAI(
    base_url="http://localhost:1234/v1",
    api_key="lm-studio",   # any string works
    model="gemma-3-1b"    # model name is ignored by LM Studio
)

# Prompt template
template = "Generate 10 interview questions in  {topic} for {experience} level candidate"

prompt_template = ChatPromptTemplate.from_template(template)

while True:
    topic= input("Enter your technology of interest >> ")
    experience=input("Enter your experience level(fresher,intermmediate,advanced)>>")

    if topic.lower() == "quit" and experience.lower()=="quit":
        break

    # Create prompt
    prompt = prompt_template.invoke({"topic": topic,"experience":experience})

    # Stream response
    with open("interview_question.txt","w",encoding="utf-8") as file:
        for chunk in llm.stream(prompt):
            print(chunk.content, end="", flush=True)
            file.write(chunk.content)
        print("\n")
print("Interview Questions saved in Interview_question.txt")

    



