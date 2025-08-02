from agents import Agent, Runner, handoffs
from connection import config
import asyncio



Lyrics_Agent= Agent(
    name = "Lyrics_Agent",
    instructions="Handles Lyrics Poem"
)



Narrative_Agent= Agent(
    name = "Narrative_Agent",
    instructions="Handles Narrative Poem"
)




Dramatic_Agent= Agent (
    name = "Dramatic_Agent",
    instructions="Handles Dramatic Poem"
)


Parent_agent = Agent(
    name="Parent_Agent",
    instructions="""You are the Parent Agent. Your task is to:
    1. Analyze the user's poem (2 stanzas).
    2. Determine whether it is a Lyric, Narrative, or Dramatic poem.
    3. Provide a clear explanation of why it belongs to that category.
    4. Then, hand off the task to the most suitable sub-agent:
        - Lyrics_Agent for emotional or expressive poems
        - Narrative_Agent for poems that tell a story
        - Dramatic_Agent for poems that include dialogue or intense emotion

    Be thoughtful and brief in your explanation. Then let the correct agent continue the response.
    """,
    handoffs=[Lyrics_Agent,Dramatic_Agent,Narrative_Agent]

)


def get_multiline_input(prompt_msg="📥 Paste your poem (ENTER twice to finish):"):
    print(prompt_msg)
    lines = []
    while True:
        line = input()
        if line == "":
            break
        lines.append(line)
    return "\n".join(lines)

async def main(poem_input):
        result = await Runner.run(
              Parent_agent,
              poem_input,
              run_config=config)
       
        print("\n📚 Analysis:\n")

        print(result.final_output)
        # print("Last Agent ==> ",result.last_agent.name)

if __name__ == "__main__":
    print("🎉 Welcome to the Poetry Analyzer with Agent Handoff!\n")
    poem_input = get_multiline_input()
    print("\n🤖 Triage Agent is analyzing your poem...\n")
    asyncio.run(main(poem_input))
    print("\n✅ Done. Thanks for using the Poetry Agent!")