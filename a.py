import uvicorn

from transient import Transient
from transient.response import Response

app = Transient()

@app.get('/')
async def test():
    return Response('Hello, World!')


uvicorn.run(app)
