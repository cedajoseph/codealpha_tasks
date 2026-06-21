import datetime
class chatbot:
	def __init__(self):
		self.name="Python Bot"
	def reply(self,user):
		if user=="hello":
			return "Hi!"
		elif user=="hi":
			return "Hi!"
		elif user =="hey":
			return "Hey!"
		elif "how are you" in user:
			return "I'm fine, thanks!"
		elif "time" in user:
			return "Current time: " + str(datetime.datetime.now())
		elif "name" in user:
			return "I am " + self.name
		elif "bye" in user:
			return "Goodbye! Have a nice day."
		elif "thank" in user:
			return "You're welcome!"
		elif "date" in user:
			return "Today's date: "+str(datetime.date.today())
		else:
			return "T don't understand"
bot = chatbot()

print("Chat with",bot.name)
print("====================")
while True:
	user=input("You: ").lower()
	answer=bot.reply(user)
	print("Bot:",answer)
	if user=="bye":
		break
