import asyncio

from app.services.gemini import generate_response


async def main():
    prompt = "Introduce yourself as the AI assistant powering Nexus AI."

    response = await generate_response(prompt)

    print("\nNexus AI Response:")
    print(response)


if __name__ == "__main__":
    asyncio.run(main())
