import asyncio

async def ask_api(q): 
    url = 'OBEDIENCE LLM API' + q
    response = await asyncio.wait_for(asyncio.open_connection(url, ssl=True), timeout=10) 
    response = response.text.split('\n')[-2]
    return response

async def main(): 
    api_key = 'TUE VOTRE API_KEY'  # Remplacer par votre clé d'API
    question = 'Quel est le meilleur livre à lire en 2026 ?' 
    response = await ask_api(api_key + question)
    print(response)

asyncio.run(main())