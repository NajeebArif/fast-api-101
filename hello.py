from fastapi import FastAPI, Body, Header, Response, Request, status

app = FastAPI()

@app.get("/hi")
def greet(who: str, some_header: str = Header(), user_agent: str = Header()):
    optional_greeter = f" {who} with additional header {some_header}" if some_header else f" {who}"
    print(user_agent)
    return f"Hello World{optional_greeter}!"

@app.get("/hi/{who}")
def greet(who: str):
    return f"Hello {who}"

@app.post("/hi")
def greet(who: str = Body(embed=True)):
    return f"Hello {who}"

@app.get(path="/happy", status_code=201)
def happy():
    return ":-)"

@app.get("/hi/{name}/{value}")
def greet(name: str, value: str, response: Response):
    response.headers[name] = value
    return f"Hello buddy! check the response headers"

from datetime import datetime, timezone
from pydantic import BaseModel

class TagIn(BaseModel):
    tag: str

class Tag(BaseModel):
    tag: str
    created_at: datetime
    secret: str

class TagOut(BaseModel):
    tag: str
    created_at: datetime

tag_store = {}

@app.post("/tag")
def tag(tag_in: TagIn):
    tag: Tag = Tag(tag=tag_in.tag, created_at=datetime.now(timezone.utc), secret="shhhh")
    tag_store[tag.tag] = tag
    return tag_in.tag

class TagNotFound(Exception):
    def __init__(self, tag: str, message: str = "tag not found in the store!"):
        self.tag = tag
        self.message = message
        super().__init__(self.message)

from fastapi.responses import JSONResponse
from fastapi.exceptions import HTTPException

@app.exception_handler(TagNotFound)
async def tag_not_found_exception_handler(req: Request, exc: TagNotFound):
    return JSONResponse(
        status_code=status.HTTP_404_NOT_FOUND,
        content={
            "error": "ResourceNotFound",
            "detail": f"{exc.message}, (Tag: {exc.tag})",
            "path": str(req.url)
        }
    )

@app.get("/tag/{tag_name}", response_model=TagOut)
def get_tag(tag_name: str):
    if tag_name in tag_store:
        return tag_store[tag_name]
    else:
        raise TagNotFound(tag_name)
        # raise HTTPException(
        #     status_code=status.HTTP_404_NOT_FOUND,
        #     detail=f"Tag {tag_name} not found"
        # )


