import enum

class TestStatus(str, enum.Enum):
    DRAFT = "DRAFT"
    READY = "READY"
    EXECUTING = "EXECUTING"
    PASSED = "PASSED"
    FAILED = "FAILED"
    BLOCKED = "BLOCKED"
    SKIPPED = "SKIPPED"

class TestCaseType(str, enum.Enum):
    MANUAL = "MANUAL"
    AUTOMATED = "AUTOMATED"

class Priority(str, enum.Enum):
    LOW = "LOW"
    MEDIUM = "MEDIUM"
    HIGH = "HIGH"
    CRITICAL = "CRITICAL"

class DefectSeverity(str, enum.Enum):
    MINOR = "MINOR"
    MAJOR = "MAJOR"
    CRITICAL = "CRITICAL"

class DefectStatus(str, enum.Enum):
    OPEN = "OPEN"
    IN_PROGRESS = "IN_PROGRESS"
    RESOLVED = "RESOLVED"
    CLOSED = "CLOSED"

class EntityType(str, enum.Enum):
    PROJECT = "PROJECT"
    REQUIREMENT = "REQUIREMENT"
    TEST_PLAN = "TEST_PLAN"
    TEST_CASE = "TEST_CASE"
    TEST_EXECUTION = "TEST_EXECUTION"
