from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI()

# Allow your frontend (localhost:5173) to talk to backend (localhost:8000)
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

profiles = [
    {"id": 1, "name": "Priya Sharma", "role": "Actor", "city": "Mysuru", "experience_years": 4, "skills": ["Acting", "Dance"], "bio": "Theatre actor from Mysuru"},
    {"id": 2, "name": "Arjun Gowda", "role": "DOP", "city": "Bengaluru", "experience_years": 6, "skills": ["Cinematography", "Lighting"], "bio": "DOP who loves natural light"},
    {"id": 3, "name": "Meera Nair", "role": "Writer", "city": "Mangaluru", "experience_years": 3, "skills": ["Screenwriting", "Dialogue"], "bio": "Writer for short films"},
    {"id": 4, "name": "Kiran Kumar", "role": "Editor", "city": "Bengaluru", "experience_years": 5, "skills": ["Premiere Pro", "Color Grading"], "bio": "Editor for indie Kannada films"},
    {"id": 5, "name": "Divya Rao", "role": "Actor", "city": "Hubballi", "experience_years": 2, "skills": ["Acting", "Singing"], "bio": "New actor, trained in Yakshagana"},
]

@app.get("/")
def home():
    return {"message": "Kala Vedike Backend is running!"}

@app.get("/profiles")
def get_profiles():
    return profiles