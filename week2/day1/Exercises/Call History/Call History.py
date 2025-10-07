class Phone:
    def __init__(self,phone_number):
        self.phone_number=phone_number
        self.call_history=[]
        self.messages=[]
    
    def call(self,other_phone):
        call_record = f"{self.phone_number} called {other_phone.phone_number}"
        print(call_record)
        self.call_history.append(call_record)
    
    def show_call_history(self):
        print("\n Call History:")
        if not self.call_history:
            print("No calls yet.")
        else:
            for call in self.call_history:
                print(f" - {call}")

    def send_message(self, other_phone, content):
        message = {
            "to": other_phone.phone_number,
            "from": self.phone_number,
            "content": content
        }
        self.messages.append(message)

        other_phone.messages.append(message)

        print(f"Message sent from {self.phone_number} to {other_phone.phone_number}: '{content}'")




    def show_messages(self):
        print(f"\nAll messages for {self.phone_number}:")
        if not self.messages:
            print("No messages yet.")
        else:
            for msg in self.messages:
                print(f"From: {msg['from']} → To: {msg['to']} | Content: {msg['content']}")

    def show_outgoing_messages(self):
        print(f"\nOutgoing messages from {self.phone_number}:")
        outgoing = [m for m in self.messages if m["from"] == self.phone_number]
        if not outgoing:
           print("No outgoing messages.")
        else:
            for msg in outgoing:
               print(f"To: {msg['to']} | Content: {msg['content']}")
    

    def show_incoming_messages(self):
        print(f"\n Incoming messages for {self.phone_number}:")
        incoming = [m for m in self.messages if m["to"] == self.phone_number]
        if not incoming:
            print("No incoming messages.")
        else:
            for msg in incoming:
                print(f"From: {msg['from']} | Content: {msg['content']}")

    
    

    def show_messages_from(self, other_phone_number):
            print(f"\n Messages between {self.phone_number} and {other_phone_number}:")
            related = [m for m in self.messages if (m["from"] == other_phone_number and m["to"] == self.phone_number)]
            if not related:
                print(f"No messages from {other_phone_number}.")
            else:
                for msg in related:
                    print(f"From: {msg['from']} | Content: {msg['content']}")


# Create phones
phone1 = Phone("0680922449")
phone2 = Phone("0611223344")
phone3 = Phone("0707070707")

# Calls
phone1.call(phone2)
phone2.call(phone3)

# Messages
phone1.send_message(phone2, "Hey Sarah!")
phone2.send_message(phone1, "Hey Oussama, how are you?")
phone1.send_message(phone2, "I`m fine, thanks!")
phone3.send_message(phone1, "Hello from phone3!")

# Show histories
phone1.show_call_history()
phone1.show_messages()
phone1.show_outgoing_messages()
phone1.show_incoming_messages()
phone1.show_messages_from("0611223344")
