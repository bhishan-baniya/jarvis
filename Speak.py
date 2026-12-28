import win32com.client
import webbrowser
import datetime
speaker=win32com.client.Dispatch('SAPI.SpVoice') #search engine 
speaker.speak("hi!How can i help you sir?")
choice = input("enter your choice:").lower().strip()

 
if choice == "y":
    speaker.speak("Okay")

elif choice == "n":
    speaker.speak("Thanks")


else:
    speaker.speak("Sorry")
