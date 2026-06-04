from langchain_openai import ChatOpenAI
from langchain_core.prompts import ChatPromptTemplate
# import the ChatOpenAI class
from langchain_groq import ChatGroq

# import os to load the environment variables
import os

# import dotenv to load environment variables
from dotenv import load_dotenv

# this function will load all the key-value pairs from .env file as well
load_dotenv()

import json
#template="""generate {number} MCQ on {topic} with {difficulty}"""
number=input("Enter how many number of questions you want to create >>")
topic= input("Enter your technology of interest >> ")
difficulty=input("Enter your difficulty level(fresher,intermmediate,advanced)>>")



# Prompt template
template="""generate exactly {number} MCQ question on {topic} for {difficulty} level output should be in Output:
            along with options tagging then as A,B, C, D and give explaination for each option  and then correct option  also make sure you save the quiz in json fomat as shown as the Example dont ask followup quetsions and dont explain
            generate exactly {number} MCQ question"""
prompt_template = ChatPromptTemplate.from_template(template)


# create an object of ChatOpenAI to communicate with GPT
model = ChatGroq(model="llama-3.1-8b-instant", temperature=0.7)



# send an input to the GPT using a prompt
# result = model.invoke(prompt)

# wait till the entire result is available
# print(result)
# print(result.content)

# do not wait for the entire result, instead print the result as it gets generated
#for chunk in model.stream(prompt):
#print(chunk.content,end="")


# Create prompt
prompt = prompt_template.invoke({
        "number":number,
        "topic": topic,
        "difficulty": difficulty
    })
responce =model.invoke(prompt)
quiz_json=responce.content
#print(quiz_json)

#save responce
with open("quiz.json","w",encoding="utf-8") as file:
   file.write(quiz_json)
print("Interview Questions saved in quiz.json ")

    



