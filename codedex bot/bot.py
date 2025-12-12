import discord
import requests
import json

#Defines get_meme as a function
def get_meme():
  response = requests.get('https://meme-api.com/gimme')
  json_data = json.loads(response.text)
  return json_data['url']
#Defines MyClient as a class
class MyClient(discord.Client):
  async def on_ready(self):
    print('Logged on as {0}!'.format(self.user))
  async def on_message(self, message):
    if message.author == self.user:
      return
    #If user sends the message "$hello" then the bot will message "Hello World!"
    if message.content.startswith('$hello'):
      await message.channel.send('Hello World! ')
    #If user sends the message "$meme" this will send a random meme from the memebot API
    if message.content.startswith('$meme'):
      await message.channel.send(get_meme())
#Gives the bot the ability to send messages
intents = discord.Intents.default()
intents.message_content = True
#Logs on using the discord token inputted
client = MyClient(intents=intents)
client.run('token') #<-- Put token here