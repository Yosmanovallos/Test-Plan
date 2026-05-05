import pytest
from app.repositories import user_repo, project_repo
from app.schemas.user import UserCreate
from app.schemas.project import ProjectCreate

@pytest.mark.asyncio
async def test_user_repository_crud(db_session):
    # Create
    user_in = UserCreate(email="crud@example.com", password="password")
    user = await user_repo.create(db_session, obj_in=user_in)
    assert user.email == "crud@example.com"
    assert user.id is not None
    
    # Read
    user_read = await user_repo.get(db_session, id=user.id)
    assert user_read is not None
    assert user_read.email == "crud@example.com"
    
    # Update
    user = await user_repo.update(db_session, db_obj=user, obj_in={"is_active": False})
    assert user.is_active is False
    
    # Delete (assuming no soft delete for User)
    await user_repo.remove(db_session, id=user.id)
    user_read = await user_repo.get(db_session, id=user.id)
    assert user_read is None

@pytest.mark.asyncio
async def test_project_repository_crud(db_session, test_user):
    # Create
    project_in = ProjectCreate(name="Test Project", key="TEST", owner_id=test_user.id)
    project = await project_repo.create(db_session, obj_in=project_in)
    assert project.name == "Test Project"
    
    # Read
    project_read = await project_repo.get(db_session, id=project.id)
    assert project_read is not None
    
    # Soft Delete
    await project_repo.remove(db_session, id=project.id)
    project_read = await project_repo.get(db_session, id=project.id)
    assert project_read is None # Soft deleted items shouldn't be returned by get
