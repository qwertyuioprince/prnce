import discord
import requests

TOKEN = "MTUwNDI4Nzg5MjM2MzU0Mjc1MA.G8wkHi.WddsiuoVGk3vOprwWHAS5NBzCp_hc3RyFi8bCs"
WEBHOOK_URL = "https://discord.com/api/webhooks/1504285831974883429/rDgArvrCTQAKW2yYFxyqczKVHsT1hkbWZB-7o4k05pa1ZguKW1Oe9yXCiAzOCzlsIUuu"

intents = discord.Intents.default()
intents.members = True

client = discord.Client(intents=intents)

@client.event
async def on_member_join(member):
    data = {
        "content": f"WELCOME SA ASHBURNS PUTANGINAMO WAG KA MAHIHIYANG LUMAPAG {member.mention} DAHIL JAN {member.guild.member_count} MEMBERS NA KAMI"
    }

    requests.post(WEBHOOK_URL, json=data)

client.run(TOKEN)