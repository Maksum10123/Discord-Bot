import discord
from discord import Message
from discord.ext import commands
from config import TOKEN, DB_FILENAME
from db.database_manager import DBManager


class MyBot(commands.Bot):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.initial_extensions = ["cogs.weather", "cogs.moderator", "cogs.mikio"]
        self.db = DBManager(DB_FILENAME)

    async def setup_hook(self):
        for ext in self.initial_extensions:
            await self.load_extension(ext)

    def get_log_channel(self, guild_id):
        return self.get_channel(self.db.get_channel(guild_id=guild_id))


    async def on_ready(self):
        await self.tree.sync(guild=None)
        print("ready")

    async def on_message_delete(self, message):
        user = message.author
        username = str(user)
        user_id = user.id
        message_id = message.id
        deletion_time = discord.utils.utcnow()
        channel_name = message.channel.name
        channel_id = message.channel.id

        embed = discord.Embed(title="Сообщение было удалено",colour=discord.Colour.dark_orange())
        embed.add_field(name="Удалённое сообщение", value=f"```{message.content}```", inline=False)
        embed.add_field(name="Автор", value=f"{username} (<@{user_id}>)", inline=True)
        embed.add_field(name="Канал", value=f"{channel_name} (<#{channel_id}>)", inline=True)
        embed.set_footer(text=f"id сообщения: {message_id} - {deletion_time}")

        if message.author == self.user:
            return
        channel = self.get_log_channel(message.guild.id)
        if channel:
            await channel.send(embed=embed)

    async def on_message_edit(self, before, after):
        user = before.author
        username = str(user)
        user_id = user.id
        message_id = before.id
        deletion_time = discord.utils.utcnow()
        channel_name = before.channel.name
        channel_id = before.channel.id

        embed = discord.Embed(title="Сообщение было отредактировано", colour=0x00b0f4)
        embed.add_field(name="Старое содержимое:", value=f"```{before.content}```", inline=False)
        embed.add_field(name="Новое содержимое:", value=f"```{after.content}```", inline=False)
        embed.add_field(name="Автор", value=f"{username} <@{user_id}>", inline=True)
        embed.add_field(name="Канал", value=f"{channel_name} <@{channel_id}>", inline=True)

        embed.set_footer(text=f"id сообщения: {message_id} - {deletion_time}")
        if after.author == self.user:
            return
        channel = self.get_log_channel(after.guild.id)
        if channel:
            await channel.send(embed=embed)

    async def on_invite_create(self, invite):
        create = invite.created_at
        inviter = invite.inviter.id
        url = invite.url

        embed = discord.Embed(title="Создано новое приглашение!",colour=0xf50000)
        embed.add_field(name="Ссылка:", value=f"```{url}```", inline=False)
        embed.add_field(name="Создал:", value=f"<@{inviter}>", inline=False)
        embed.set_footer(text=f"Дата Создания {create}")
        if invite.inviter == self.user:
            return
        channel = self.get_log_channel(invite.guild.id)
        if channel:
            await channel.send(embed=embed)

    async def on_member_update(self, before, after):
        id = after.id
        user = after.mention
        avatar = after.avatar.url

        added_roles = set(after.roles) - set(before.roles)
        removed_roles = set(before.roles) - set(after.roles)

        embed = discord.Embed(title="Обновлённые роли", description=f"Участник: {user}", color=discord.Color.blurple())

        if added_roles:
            embed.add_field(name="Новые роли",value="\n".join(role.mention for role in added_roles), inline=False)

        if removed_roles:
            embed.add_field(name="Удалённые роли", value="\n".join(role.mention for role in removed_roles), inline=False)

        embed.set_thumbnail(url=avatar)
        embed.set_footer(text=f"ID юзера: {id}")

        if after.mention == self.user:
            return
        channel = self.get_log_channel(after.guild.id)
        if channel:
            await channel.send(embed=embed)


bot = MyBot(command_prefix="!@#$%^&*(", intents=discord.Intents.all())

bot.run(TOKEN) # use .env
