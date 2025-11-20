import asyncio

from claude_agent_sdk import (
    AssistantMessage,
    ClaudeSDKClient,
    ResultMessage,
    TextBlock,
)


async def run_agent():
    """Interactive streaming agent that allows continuous conversation."""
    print("=== Claude Agent ===")
    print("Type your questions and press Enter. Type 'quit' or 'exit' to end the conversation.\n")

    async with ClaudeSDKClient() as client:
        while True:
            try:
                # Get user input
                user_input = input("You: ").strip()
                
                # Check for exit commands
                if user_input.lower() in ['quit', 'exit', 'q']:
                    print("\nGoodbye!")
                    break
                
                # Skip empty input
                if not user_input:
                    continue
                
                # Send query to Claude
                await client.query(user_input)
                
                # Receive and display response
                print("Claude: ", end="", flush=True)
                response_started = False
                async for msg in client.receive_response():
                    if isinstance(msg, AssistantMessage):
                        for block in msg.content:
                            if isinstance(block, TextBlock):
                                if response_started:
                                    print(block.text, end="", flush=True)
                                else:
                                    print(block.text, end="", flush=True)
                                    response_started = True
                    elif isinstance(msg, ResultMessage):
                        print()  # New line after response completes
                
                print()  # Extra newline for readability
                
            except KeyboardInterrupt:
                print("\n\nInterrupted. Goodbye!")
                break
            except EOFError:
                print("\n\nGoodbye!")
                break
            except Exception as e:
                print(f"\nError: {e}")
                print("Continuing...\n")


async def main():
    """Run the agent."""
    await run_agent()


if __name__ == "__main__":
    asyncio.run(main())