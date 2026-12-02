import os
import unittest

from fastapi.testclient import TestClient
from sqlalchemy import create_engine, func, select
from sqlalchemy.orm import sessionmaker
from sqlalchemy.pool import StaticPool

os.environ["SQLALCHEMY_DATABASE_URL"] = "sqlite://"

from fastapi_blog.database import Base, get_db  # noqa: E402
from fastapi_blog.main import app  # noqa: E402
from fastapi_blog.models import Post  # noqa: E402


engine = create_engine(
    "sqlite://",
    connect_args={"check_same_thread": False},
    poolclass=StaticPool,
)
TestingSessionLocal = sessionmaker(autoflush=False, bind=engine)


def override_get_db():
    with TestingSessionLocal() as db:
        yield db


class CreatePostTestCase(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        Base.metadata.create_all(bind=engine)
        app.dependency_overrides[get_db] = override_get_db
        cls.client = TestClient(app, raise_server_exceptions=False)

    @classmethod
    def tearDownClass(cls):
        app.dependency_overrides.clear()
        Base.metadata.drop_all(bind=engine)
        engine.dispose()

    def test_create_post_persists_post_and_returns_author(self):
        user_response = self.client.post(
            "/api/users",
            json={"username": "course-user", "email": "course@example.com"},
        )
        self.assertEqual(201, user_response.status_code)
        user = user_response.json()

        response = self.client.post(
            "/api/posts",
            json={
                "title": "SQLAlchemy post",
                "content": "Persisted through the API",
                "user_id": user["id"],
            },
        )

        self.assertEqual(201, response.status_code)
        body = response.json()
        self.assertEqual("SQLAlchemy post", body["title"])
        self.assertEqual(user["id"], body["user_id"])
        self.assertEqual("course-user", body["author"]["username"])

        with TestingSessionLocal() as db:
            post_count = db.scalar(select(func.count()).select_from(Post))

        self.assertEqual(1, post_count)


if __name__ == "__main__":
    unittest.main()
