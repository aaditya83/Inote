from fastapi import APIRouter, Request
from models.note import Note
from config.db import client
from schema.note import noteconvertlist, noteconvert
from fastapi.responses import HTMLResponse
from fastapi.templating import Jinja2Templates

note=APIRouter()

templates = Jinja2Templates(directory="templates")

@note.get("/", response_class=HTMLResponse)
async def read_item(request: Request):
    docs = client.notes.nodes.find()
    notes = []
    for doc in docs:
        notes.append({
            "id": str(doc.get("_id")),
            "title": doc.get("title"),
            "content": doc.get("content"),
            "important": doc.get("important")
        })
    return templates.TemplateResponse(
        request=request,
        name="item.html",
        context={"notes": notes}
    )

@note.post("/")
async def add_note(request: Request):
    form = await request.form()
    formdict = dict(form)
    formdict["important"] = formdict.get("important") == "on"
    inserted = client.notes.nodes.insert_one(formdict)
    return {"success": True}