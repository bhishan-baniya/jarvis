import win32com.client
import webbrowser
import datetime
speaker=win32com.client.Dispatch('SAPI.SpVoice') #search engine 
speaker.speak("hi!How can i help you sir?")
while True:
    now = datetime.datetime.now()
    current_date = now.strftime("%d %B %Y")#%d=date %B= month %Y=year
    current_time=now.strftime("%I : %M %p") #%I=hour %M=minute %p=AM/pm
    command = input("enter your command:").lower().strip()
    if "youtube" in command:
        speaker.speak("Openning youtube boss:")
        webbrowser.open("https://www.youtube.com") 
    elif "open google" in command:
        speaker.speak("Openning google buddy:")
        webbrowser.open("https://www.google.com") 
    elif "today date and time" in command:
        speaker.speak("today date is :" + current_date)
        speaker.speak("Current time is :" + current_time)
    else:
        speaker.speak("sorry sir! can't find your command")
    choice = input("Do you want to countinue[Y/N]").lower().strip()
    if choice =="y" :
        speaker.speak("okyy tell me your next command:")
    elif choice =="n":
        speaker.speak("thanks have a nice day sir !!")
        break
    else:
        speaker.speak("so sorry I can't find your command ")
        break
