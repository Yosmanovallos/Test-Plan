from app.repositories.base import BaseRepository
from app.models.user import User
from app.models.project import Project
from app.models.requirement import Requirement
from app.models.test_plan import TestPlan
from app.models.test_case import TestCase
from app.models.test_step import TestStep
from app.models.test_set import TestSet
from app.models.execution import TestExecution, ExecutionStep
from app.models.document import Document
from app.models.defect import Defect
from app.models.ai import AIGenerationLog, AIModelConfig

from app.schemas.user import UserCreate, UserUpdate
from app.schemas.project import ProjectCreate, ProjectUpdate
from app.schemas.requirement import RequirementCreate, RequirementUpdate
from app.schemas.test_plan import TestPlanCreate, TestPlanUpdate
from app.schemas.test_case import TestCaseCreate, TestCaseUpdate
from app.schemas.test_step import TestStepCreate, TestStepUpdate
from app.schemas.test_set import TestSetCreate, TestSetUpdate
from app.schemas.execution import TestExecutionCreate, TestExecutionUpdate, ExecutionStepCreate, ExecutionStepUpdate
from app.schemas.document import DocumentCreate, DocumentBase
from app.schemas.defect import DefectCreate, DefectUpdate
from app.schemas.ai import AIGenerationLogCreate, AIGenerationLogBase, AIModelConfigCreate, AIModelConfigUpdate

from sqlalchemy.ext.asyncio import AsyncSession

class UserRepository(BaseRepository[User, UserCreate, UserUpdate]):
    async def create(self, db: AsyncSession, *, obj_in: UserCreate) -> User:
        from app.core.security import get_password_hash
        obj_in_data = obj_in.model_dump(exclude={"password"})
        obj_in_data["hashed_password"] = get_password_hash(obj_in.password)
        db_obj = User(**obj_in_data)
        db.add(db_obj)
        await db.commit()
        await db.refresh(db_obj)
        return db_obj

    async def get_by_email(self, db: AsyncSession, *, email: str) -> User | None:
        from sqlalchemy import select
        stmt = select(User).filter(User.email == email)
        result = await db.execute(stmt)
        return result.scalars().first()

class ProjectRepository(BaseRepository[Project, ProjectCreate, ProjectUpdate]):
    pass

class RequirementRepository(BaseRepository[Requirement, RequirementCreate, RequirementUpdate]):
    pass

class TestPlanRepository(BaseRepository[TestPlan, TestPlanCreate, TestPlanUpdate]):
    pass

class TestCaseRepository(BaseRepository[TestCase, TestCaseCreate, TestCaseUpdate]):
    pass

class TestStepRepository(BaseRepository[TestStep, TestStepCreate, TestStepUpdate]):
    pass

class TestSetRepository(BaseRepository[TestSet, TestSetCreate, TestSetUpdate]):
    pass

class TestExecutionRepository(BaseRepository[TestExecution, TestExecutionCreate, TestExecutionUpdate]):
    pass

class ExecutionStepRepository(BaseRepository[ExecutionStep, ExecutionStepCreate, ExecutionStepUpdate]):
    pass

class DocumentRepository(BaseRepository[Document, DocumentCreate, DocumentBase]):
    pass

class DefectRepository(BaseRepository[Defect, DefectCreate, DefectUpdate]):
    pass

class AIGenerationLogRepository(BaseRepository[AIGenerationLog, AIGenerationLogCreate, AIGenerationLogBase]):
    pass

class AIModelConfigRepository(BaseRepository[AIModelConfig, AIModelConfigCreate, AIModelConfigUpdate]):
    pass

user_repo = UserRepository(User)
project_repo = ProjectRepository(Project)
requirement_repo = RequirementRepository(Requirement)
test_plan_repo = TestPlanRepository(TestPlan)
test_case_repo = TestCaseRepository(TestCase)
test_step_repo = TestStepRepository(TestStep)
test_set_repo = TestSetRepository(TestSet)
test_execution_repo = TestExecutionRepository(TestExecution)
execution_step_repo = ExecutionStepRepository(ExecutionStep)
document_repo = DocumentRepository(Document)
defect_repo = DefectRepository(Defect)
ai_generation_log_repo = AIGenerationLogRepository(AIGenerationLog)
ai_model_config_repo = AIModelConfigRepository(AIModelConfig)
