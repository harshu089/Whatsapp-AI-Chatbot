from cgitb import text
from http.client import responses
import pyautogui
import pyperclip
import time
from groq import Groq

client = Groq(
    api_key=""
)

def is_last_message_from_sender(chat_text, my_name="Harshu Mishra 1"):
    # Split into lines and remove empty ones
    lines = [line.strip() for line in chat_text.split("\n") if line.strip()]
    
    if not lines:
        return False  # no messages
    
    last_line = lines[-1]

    # Check if your name is in last message
    if my_name in last_line:
        return False  # it's your message
    else:
        return True   # it's from other user
# Step 1: Click on the icon
pyautogui.click(913, 1408)
# Small delay to ensure UI responds
time.sleep(1)

while True:
    # Small delay so you can switch to the target window
    time.sleep(3)



    # Step 2: Drag to select text
    pyautogui.moveTo(822, 202)
    pyautogui.mouseDown()
    pyautogui.moveTo(1314, 1367, duration=0.5)
    pyautogui.mouseUp()

    # Step 3: Copy (Ctrl + C)
    pyautogui.hotkey('ctrl', 'c')
    pyautogui.click(1314, 1367)

    # Wait for clipboard to update
    time.sleep(0.5)

    # Step 4: Store clipboard content in a variable
    copied_text = pyperclip.paste()

    if is_last_message_from_sender(copied_text):
        continue


    print("Copied text:", copied_text)

    chat_completion = client.chat.completions.create(
        messages=[
            {
                "role": "system",
                "content": "You are a person named harshu who speaks in hindi and english. You are from India. You analyze chat messages and history and respond like harshu. Output should be the next chat response as harshu. Keep it short and natural."
            },
            {
                "role": "user",
                "content": copied_text,
            }
        ],

        model="llama-3.3-70b-versatile"
    )

    # Print the completion returned by the LLM.
    response = chat_completion.choices[0].message.content
    pyperclip.copy(response)


    # Step 5: Click at given position
    pyautogui.click(1453, 1354)
    time.sleep(0.5)

    # Step 6: Paste
    pyautogui.hotkey('ctrl', 'v')

    # Step 7: Press Enter
    pyautogui.press('enter')