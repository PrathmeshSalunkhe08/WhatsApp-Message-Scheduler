"""
twilio
datetime module
time
1-twilio client setup
2-user inputs
3-scheduling logic
4-send message
"""
#step-1
from twilio.rest import Client
from dotenv import load_dotenv
from datetime import datetime
import os
import time

load_dotenv()

account_sid = os.getenv("TWILIO_ACCOUNT_SID")
auth_token = os.getenv("TWILIO_AUTH_TOKEN")

client = Client(account_sid, auth_token)



#step 3- send mesg function

def send_whatsapp_message(recipient_number,message_body):

    try:
        message = client.messages.create(
            from_='whatsapp:+14155238886',
            body=message_body,
            
           
            to=f"whatsapp:{recipient_number}"
        )
        print(f"Message sent Suceessfully!\nMessage SID:{message.sid}")
    except Exception as e:
        print(f"An Error occured {e}")
    
#step 4- user input

name=input("Enter the recipient Name:").strip()
recipient_number=input("Enter the recipient Whatsapp Number with country code (eg.+91 xxx):").strip().replace(" ","")

print("\nEnter your message (Type END on a new line to finish):")

lines = []

while True:
    line = input()
    if line.upper() == "END":
        break
    lines.append(line)

message_body = "\n".join(lines)

print("\nMessage Preview:")
print(message_body)



#To handle datetime
date_str=input("Enter The date to send the message (YYYY-MM-DD):").strip()
time_str=input("Enter The time to to send the message (HH:MM) in 24 Hours Format:").strip()

#datetime
schedule_datetime=datetime.strptime(f"{date_str} {time_str}","%Y-%m-%d %H:%M")
current_datetime=datetime.now()

#calculate delay
time_diff=schedule_datetime-current_datetime

delay_seconds=time_diff.total_seconds()

if delay_seconds<=0:
    print('The specified time is in past.Please Enter future time and date')

else:
    print(F"Message schedule to be sent to {name} at {schedule_datetime}.")

    #wait 
    time.sleep(delay_seconds)#1000
    #send mesg
    send_whatsapp_message(recipient_number,message_body)




    
