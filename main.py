import uvicorn
import webbrowser
from threading import Timer
from pathlib import Path
from fastapi import FastAPI, Request
from fastapi.responses import HTMLResponse
from fastapi.templating import Jinja2Templates
from lost_items import router as lost_router
from found_items import router as found_router
from matching import router as matching_router

app = FastAPI(title='Smart Lost & Found Matching System')
templates = Jinja2Templates(directory=str(Path(__file__).parent / 'templates'))

app.include_router(lost_router)
app.include_router(found_router)
app.include_router(matching_router)


@app.get('/', tags=['Home'], response_class=HTMLResponse)
def home(request: Request):
    return templates.TemplateResponse(request=request, name='index.html')
if __name__ == "__main__":
    Timer(2, lambda: webbrowser.open("http://127.0.0.1:8000/")).start()
    uvicorn.run(app, host="127.0.0.1", port=8000)