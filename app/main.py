from fastapi import FastAPI
from app.api.routes import user, post, story
from app.db.session import engine
from app.models import user as user_model, post as post_model, story as story_model, tac as tac_model

app = FastAPI(title="FastAPI Social API")

app.include_router(user.router, prefix="/users", tags=["Users"])
app.include_router(post.router, prefix="/posts", tags=["Posts"])
app.include_router(story.router, prefix="/stories", tags=["Stories"])

@app.on_event("startup")
async def startup():
    async with engine.begin() as conn:
        await conn.run_sync(user_model.Base.metadata.create_all)
        await conn.run_sync(post_model.Base.metadata.create_all)
        await conn.run_sync(story_model.Base.metadata.create_all)
        await conn.run_sync(tac_model.Base.metadata.create_all)
