from backend.app.db import Base, engine
from backend.app.models.issue import Issue

print("📦 Creating database tables...")
Base.metadata.create_all(bind=engine)
print("✅ Tables created successfully!")
