import asyncio
from app.core.database import async_session_maker
from app.models.user import User
from app.models.project import Project
from app.models.ai import AIModelConfig
from app.core.security import get_password_hash

from sqlalchemy import text

async def seed_data():
    async with async_session_maker() as db:
        # Check if user exists
        user = await db.execute(text("SELECT id FROM users WHERE email = 'demo@example.com'"))
        if user.fetchone():
            print("Data already seeded.")
            return

        # Create demo user
        demo_user = User(
            email="demo@example.com",
            hashed_password=get_password_hash("demo123"),
            is_active=True
        )
        db.add(demo_user)
        await db.commit()
        await db.refresh(demo_user)

        # Create demo project
        demo_project = Project(
            name="Demo Project",
            key="DEMO",
            description="A demo project for testing.",
            owner_id=demo_user.id
        )
        db.add(demo_project)
        await db.commit()
        await db.refresh(demo_project)

        # Create default AI configs
        configs = [
            AIModelConfig(
                user_id=demo_user.id, provider="openai", model_name="gpt-4o", display_name="OpenAI GPT-4o",
                is_default=True, temperature=0.7, supports_vision=True, is_free=False
            ),
            AIModelConfig(
                user_id=demo_user.id, provider="anthropic", model_name="claude-3-5-sonnet-20240620", display_name="Anthropic Claude 3.5 Sonnet",
                is_default=False, temperature=0.7, supports_vision=True, is_free=False
            ),
            AIModelConfig(
                user_id=demo_user.id, provider="google", model_name="gemini-1.5-pro", display_name="Google Gemini 1.5 Pro",
                is_default=False, temperature=0.7, supports_vision=True, is_free=False
            ),
            AIModelConfig(
                user_id=demo_user.id, provider="groq", model_name="llama3-70b-8192", display_name="Groq Llama 3 70B",
                is_default=False, temperature=0.7, supports_vision=False, is_free=True
            ),
            AIModelConfig(
                user_id=demo_user.id, provider="ollama", model_name="llama3", display_name="Local Ollama Llama 3",
                is_default=False, temperature=0.7, supports_vision=False, is_free=True, base_url="http://localhost:11434"
            )
        ]
        db.add_all(configs)
        await db.commit()

        print("Seeding completed successfully.")

if __name__ == "__main__":
    asyncio.run(seed_data())
