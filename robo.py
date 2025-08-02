import os
print("Welcome to robospeaker designed by Aparna!")
print("Enter your message so that I can speak :")
print("Type 'exit' to continue")

while True:
    text = input("You: ")
    if text.lower() == "exit":
        break
    os.system(f'powershell "Add-Type –AssemblyName System.Speech; '
              f'(New-Object System.Speech.Synthesis.SpeechSynthesizer).Speak(\'{text}\')"')

