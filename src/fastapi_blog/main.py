from pathlib import Path

from fastapi import FastAPI, Request
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates

app = FastAPI()

app.mount(
    "/static",
    StaticFiles(directory=Path(__file__).parent / "static"),
    name="static",
)

templates = Jinja2Templates(directory=Path(__file__).parent / "templates")

posts: list[dict] = [
    {
        "id": 1,
        "author": "Alex Morgan",
        "title": "How AI Is Changing Everyday Work",
        "content": "Artificial intelligence helps people automate routine tasks and focus on creative problem-solving.",
        "date_posted": "2026-11-28",
    },
    {
        "id": 2,
        "author": "Jordan Lee",
        "title": "Understanding Generative AI",
        "content": "Generative AI models learn patterns from data to create new text, images, audio, and code.",
        "date_posted": "2026-11-29",
    },
    {
        "id": 3,
        "author": "Taylor Kim",
        "title": "Building Responsible AI Systems",
        "content": "Responsible AI development considers privacy, fairness, transparency, and human oversight throughout the design process.",
        "date_posted": "2026-11-30",
    },
]


@app.get("/", include_in_schema=False)  # NOT APPEAR IN DOCS
@app.get("/posts", include_in_schema=False, name="posts")  # NOT APPEAR IN DOCS
def home(request: Request):
    return templates.TemplateResponse(
        request, "home.html.j2", {"posts": posts, "title": "Home"}
    )


@app.get("/api/posts")
def get_posts():
    return posts
