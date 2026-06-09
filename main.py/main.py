import pyautogui
import time

def run_automation():
    # STEP 1: Launch Chrome browser
    print("Opening Chrome...")
    pyautogui.press("win")  # Open Windows menu
    pyautogui.write("chrome")  # Type "chrome"
    pyautogui.press("enter")  # Press Enter to launch
    time.sleep(2)  # Wait for Chrome to open
    
    # STEP 2: Navigate to Google Drive folder
    print("Navigating to Drive...")
    pyautogui.click(1733, 39)  # Click on address bar
    time.sleep(0.7)
    pyautogui.write("your_drive_url")  # Paste Drive URL
    pyautogui.press("enter")  # Navigate to link
    time.sleep(3)  # Wait for page to load
    
    # STEP 3: Download file from Drive
    print("Downloading file...")
    pyautogui.click(370, 371)  # Click on target file
    time.sleep(1)
    pyautogui.press("enter")  # Confirm selection
    time.sleep(1)
    pyautogui.rightClick(525, 365)  # Right-click for context menu
    time.sleep(0.6)
    pyautogui.click(553, 441)  # Click "Download" option
    
    # STEP 4: Open Gmail and compose email report
    print("Opening Gmail...")
    time.sleep(3)  # Wait for download to complete
    pyautogui.hotkey("ctrl", "t")  # Open new Chrome tab
    pyautogui.write("https://mail.google.com/mail/u/0/#inbox")  # Go to Gmail
    pyautogui.press("enter")  # Navigate
    time.sleep(2.4)  # Wait for Gmail to load
    
    # STEP 5: Fill in email details
    print("Composing email...")
    pyautogui.click(79, 215)  # Click Compose button
    time.sleep(0.9)
    pyautogui.write("your_email@example.com")  # Enter recipient email
    pyautogui.press("enter")  # Move to next field
    pyautogui.click(1311, 539)  # Click Subject field
    pyautogui.write("Sales report")  # Enter subject
    pyautogui.press("tab")  # Move to email body
    time.sleep(0.5)
    pyautogui.click(1294, 1008)  # Click email body area
    
    print("Automation completed!")

if __name__ == "__main__":
    run_automation()