from gemini_career import external_client
from agents import Agent, OpenAIChatCompletionsModel, Runner
from agents.run import RunConfig





class JobAgent:

    async def call(self, user_input):
        return await self.suggest_jobs(user_input)

    async def suggest_jobs(self, career):
        model= OpenAIChatCompletionsModel(
            model="gpt-3.5-turbo",
            openai_client=external_client
        )
        agent = Agent(
            name="JobAgent",
            instructions=f"List real-world job roles for the career: {career}.",
            model=model
        )
        config= RunConfig(model=model, tracing_disabled=True)
        result = await Runner.run(agent, f"Job roles for: {career}", run_config=config)
        return result.final_output