from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.config import settings
from app.database import engine, Base
from app.routers import auth, users, posts, social, courses, exams
from app.models import Role

Base.metadata.create_all(bind=engine)

app = FastAPI(
    title=settings.APP_NAME,
    description="知识学习交流平台API",
    version="1.0.0"
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.CORS_ORIGINS,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(auth.router)
app.include_router(users.router)
app.include_router(posts.router)
app.include_router(social.router)
app.include_router(courses.router)
app.include_router(exams.router)
app.include_router(exams.router_exams)
app.include_router(exams.router_practice)


@app.on_event("startup")
def startup_event():
    from app.database import SessionLocal
    db = SessionLocal()
    try:
        if db.query(Role).count() == 0:
            roles = [
                Role(id=1, name="管理员", code="admin", permissions='{"all": true}'),
                Role(id=2, name="讲师", code="teacher", permissions='{"course": true, "question": true}'),
                Role(id=3, name="学员", code="student", permissions='{"learn": true, "exercise": true}')
            ]
            db.add_all(roles)
            db.commit()
    finally:
        db.close()


@app.get("/")
def root():
    return {"message": "Welcome to Knowledge Learning Platform API", "docs": "/docs"}


@app.get("/health")
def health_check():
    return {"status": "healthy"}
