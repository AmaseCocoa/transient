from transient import Transient, Response, JSONResponse
import uvicorn


app = Transient()


@app.get("/")
async def test():
    return Response("Hello, World!")

@app.get("/sync")
def sync_resp():
    return Response("From non-async function!")


@app.get("/json")
async def json_resp():
    return JSONResponse({"message": "Hello, World!"})


uvicorn.run(app)
