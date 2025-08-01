import chainlit  as cl
from services.call import Runner


runner = Runner()

@cl.on_message
async def main(message):
    user_input = message.content
    result = await runner.call(user_input)
    await cl.Message(
        content= f"Agent ({result['agent']}): {result['response']}"
    ).send()