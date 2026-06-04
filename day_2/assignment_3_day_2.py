from langchain_openai import ChatOpenAI
from openai import OpenAI
from langchain_core.prompts import ChatPromptTemplate
# Connect to LM Studio local server
llm = ChatOpenAI(
    base_url="http://localhost:1234/v1",
    api_key="lm-studio",   # any string works
    model="gemma-3-1b"    # model name is ignored by LM Studio
)

#courses availeble
course=["Python",
       "Java",
       "Machine Learning",
       "Deep Learning",
       "Big Data"]

current_skills=input("Enter current SKills >> ")
career_goal=input("Enter career goal >> ")
experience=input("Enter Experience Level (Beginner / Intermediate / Advanced >> ")

template=""" you are a career guidance expert.use the Available courses {course}.
            User Details:
            current skills:{current_skills}
            career goal:{career_goal}
            experince :{experience}

            recommnend a best course from avaialable {course}. 
            Provide the below:
            Best Course
            Reason for Recommendation
            Learning Path (Step-by-Step)
            Estimated Duration
            Projects to Build.
            Do not ask any follow up questions and keep the conversation limited and follow excat patterns shared above"""
prompt_template = ChatPromptTemplate.from_template(template)

prompt=prompt_template.invoke(
    {
        "course":course,
        "current_skills":current_skills,
        "career_goal":career_goal,
        "experience":experience
    }   )
responce=llm.invoke(prompt)
#print(responce.content)

with open("Recommened_cours.txt","w",encoding="utf-8") as file:
    file.write(responce.content)
print("Course recoomendation file generated successfully in Recommened_cours.txt")

