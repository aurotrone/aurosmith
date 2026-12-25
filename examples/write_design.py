import asyncio

from aurosmith.environment.mgx.mgx_env import MGXEnv
from aurosmith.logs import logger
from aurosmith.roles.architect import Architect
from aurosmith.roles.di.team_leader import TeamLeader
from aurosmith.schema import Message


async def main():
    msg = "Write a TRD for a snake game"
    env = MGXEnv()
    env.add_roles([TeamLeader(), Architect()])
    env.publish_message(Message(content=msg, role="user"))
    tl = env.get_role("Mike")
    await tl.run()

    role = env.get_role("Bob")
    result = await role.run(msg)
    logger.info(result)


if __name__ == "__main__":
    asyncio.run(main())
