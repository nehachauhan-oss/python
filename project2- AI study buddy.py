# Rule Based AI Python ChatBot

import datetime
import time
name = input("swagat h, enter your name :")
presentHour = datetime.datetime.now().hour

if 5<= presentHour <= 11 :
    print("good morning,",name)
elif 11<= presentHour <= 17 :
    print("good afternoon,",name)
elif 17 <=presentHour <= 20 :
    print("good evening,",name) 
else:
    print("good night,", name)




print("Namaste! Welcome to your CharBOT")
print("you can ask me basic question , Type 'bye' to exit from the bot ")

# Chatbot Memory Creation [dictionary of respond]

responses = {
    "hello": "Hi, welcome. How can I halp you ?",
    "how are you ": " I am very fine . Thank you ",
    "who are you ": "I am smart AI chatbot ",
    "motivate me": "keep going . Every bug of your project makes you a better developer ",
    "happy":"great to hear that",
    "functions kya hota hai ": "jakar chapter 7 padho"
}

# Method / Function to get response of chatbot 

def getResponseOfBot(userQuestion):
    userQuestion = userQuestion.lower()
    for eachkey in responses :
        if eachkey in userQuestion :
            return responses [eachkey]
        
        return "I am not able to tell that yet . Mai jaldi hi ye sikh lunga "
    

# Take user input 

while True:
    user = input("your question :")
    reply = getResponseOfBot(user)
    time.sleep(0.7)
    print("Bot answer :",reply)

    if "bye" in user.lower():
        break




