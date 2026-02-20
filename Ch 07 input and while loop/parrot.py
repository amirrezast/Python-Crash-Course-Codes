prompt = f"If you tell us message, I Will repeeat it: "
prompt += f"\n(Enter quit to end program). "

active = True
while active:
    message = input(prompt)
    
    if message == 'quit':
        active = False
        
    else:
        print(message)