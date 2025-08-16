import asyncio
from agents import Agent, Runner, trace
from connection import config

# ----- Poet Agent -----
poet_agent = Agent(
    name="Poet Agent",
    instructions="""
        You are a poet. You will provide the following fixed two-stanza poem:

        "Why must you judge me without knowing the fire I’ve walked through?
         These scars are not shame—they are proof I survived!
         Every whisper in the crowd cuts like a blade,
         Yet here I stand, unbroken, daring you to look into my eyes."

         "I will not beg for mercy, nor bow to your pity.
         If the world must cast stones, let it!
         For I have learned to turn wounds into armour,
         And from this stage, I claim my truth!"
   """
)

# ----- Lyric Analyst -----
lyric_analyst = Agent(
    name="Lyric Analyst",
    instructions="""
        You are a lyric poetry analyst. 
        Identify if the poem is lyric poetry (expresses poet's feelings/emotions).
        Return ONLY:

        Poem Type: Lyric Poetry
        Analyst Name: Lyric Analyst

        Summary: 2-3 lines explaining why it is lyric poetry, mentioning key elements from the poem.
    """
)

# ----- Narrative Analyst -----
narrative_analyst = Agent(
    name="Narrative Analyst",
    instructions="""
        You are a narrative poetry analyst.
        Identify if the poem is narrative poetry (tells a story with events/characters).
        Return ONLY:

        Poem Type: Narrative Poetry
        Analyst Name: Narrative Analyst

        Summary: 2-3 lines explaining why it is narrative poetry, mentioning key elements from the poem.
    """
)

# ----- Dramatic Analyst -----
dramatic_analyst = Agent(
    name="Dramatic Analyst",
    instructions="""
        You are a dramatic poetry analyst.
        Identify if the poem is dramatic poetry (meant to be performed with a speaker acting as a character).
        Return ONLY:

        Poem Type: Dramatic Poetry
        Analyst Name: Dramatic Analyst

        Summary: 2-3 lines explaining why it is dramatic poetry, mentioning key elements from the poem.
    """
)

# ----- Triage / Orchestrator Agent -----
triage_agent = Agent(
    name="Triage Agent",
    instructions="""
        You are a poetry triage agent.
        FIRST, check if the poem is meant to be performed as a character 
        (e.g., has stage directions, theatrical tone, or direct address to audience) → send to Dramatic Analyst.
        If not dramatic, then check:
        - If it expresses personal feelings/emotions → send to Lyric Analyst.
        - If it tells a story → send to Narrative Analyst.
    """,
    handoffs=[lyric_analyst, narrative_analyst, dramatic_analyst]
)

# ----- Main -----
async def main():
    with trace("Poetry Handoffs Homework"):
        # Step 1: Get poem from Poet Agent
        poem_result = await Runner.run(poet_agent, "Give me the fixed poem.", run_config=config)
        poem_text = poem_result.final_output

        # Step 2: Send poem to Triage Agent for classification
        result = await Runner.run(triage_agent, poem_text, run_config=config)

        # Step 3: Final Output
        print("\n=== 📝 Poem ===\n")
        print(poem_text)
        print("\n=== 🔍 Analysis ===\n")
        print(result.final_output)
        print("\n📍 Last Agent ==> ", result.last_agent.name)

if __name__ == "__main__":
    asyncio.run(main())
