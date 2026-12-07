import fluxer
from fluxer import Cog
from fluxer.checks import has_permission
import logging

logger = logging.getLogger(__name__)


class Admin(Cog):
    def __init__(self, bot: fluxer.Bot):
        super().__init__(bot)

    @Cog.command()
    @has_permission(fluxer.Permissions.KICK_MEMBERS)
    async def kick(self, ctx: fluxer.Message):
        logger.info(f"Received kick command from {ctx.author.display_name}")

        split_message = ctx.content.split()
        if len(split_message) != 2:
            await ctx.reply("Usage: !kick <user_id>")
            return

        user_id = split_message[1]

        if ctx.guild_id is None:
            await ctx.reply("This command can only be used in a server.")
            return
        guild = await self.bot.fetch_guild(str(ctx.guild_id))

        try:
            await guild.kick(int(user_id))
            await ctx.reply(f"User with ID {user_id} has been kicked.")
            logger.info(f"Kicked user with ID {user_id}")
        except Exception as e:
            await ctx.reply(
                "Failed to kick user, please check with the bot owner for more details."
            )
            logger.error(f"Failed to kick user with ID {user_id}. Error: {e}")


async def setup(bot: fluxer.Bot):
    await bot.add_cog(Admin(bot))
