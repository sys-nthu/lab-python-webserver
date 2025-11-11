from aiohttp import web
import asyncio

async def handle(request):
    # "pauses" this function, but lets the
    # event loop work on other requests.
    await asyncio.sleep(0.02)     
    return web.Response(text="Hello World")

app = web.Application()
app.add_routes([web.get('/', handle)])

if __name__ == '__main__':
    web.run_app(app, port=8082)