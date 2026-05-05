# API Contract

## [GET] /health
**Tags**: 

**Summary**: Health Check

## [GET] /health/db
**Tags**: 

**Summary**: Db Health Check

## [POST] /api/v1/auth/login
**Tags**: Auth

**Summary**: Login Access Token

## [GET] /api/v1/auth/me
**Tags**: Auth

**Summary**: Read Users Me

## [GET] /api/v1/projects/
**Tags**: Projects

**Summary**: List Projects

## [POST] /api/v1/projects/
**Tags**: Projects

**Summary**: Create Project

## [GET] /api/v1/projects/{project_id}
**Tags**: Projects

**Summary**: Get Project

## [PUT] /api/v1/projects/{project_id}
**Tags**: Projects

**Summary**: Update Project

## [DELETE] /api/v1/projects/{project_id}
**Tags**: Projects

**Summary**: Delete Project

## [GET] /api/v1/test-plans/
**Tags**: Test Plans

**Summary**: List Test Plans

## [POST] /api/v1/test-plans/
**Tags**: Test Plans

**Summary**: Create Test Plan

## [GET] /api/v1/test-plans/{plan_id}
**Tags**: Test Plans

**Summary**: Get Test Plan

## [PUT] /api/v1/test-plans/{plan_id}
**Tags**: Test Plans

**Summary**: Update Test Plan

## [DELETE] /api/v1/test-plans/{plan_id}
**Tags**: Test Plans

**Summary**: Delete Test Plan

## [GET] /api/v1/test-cases/
**Tags**: Test Cases

**Summary**: List Test Cases

## [POST] /api/v1/test-cases/
**Tags**: Test Cases

**Summary**: Create Test Case

## [GET] /api/v1/test-cases/{case_id}
**Tags**: Test Cases

**Summary**: Get Test Case

## [PUT] /api/v1/test-cases/{case_id}
**Tags**: Test Cases

**Summary**: Update Test Case

## [DELETE] /api/v1/test-cases/{case_id}
**Tags**: Test Cases

**Summary**: Delete Test Case

## [GET] /api/v1/executions/
**Tags**: Executions

**Summary**: List Executions

## [POST] /api/v1/executions/
**Tags**: Executions

**Summary**: Start Execution

## [PUT] /api/v1/executions/{execution_id}
**Tags**: Executions

**Summary**: Update Execution

## [POST] /api/v1/executions/steps
**Tags**: Executions

**Summary**: Add Step Result

## [PUT] /api/v1/executions/steps/{step_id}
**Tags**: Executions

**Summary**: Update Step Result

## [POST] /api/v1/documents/upload
**Tags**: Documents

**Summary**: Upload Document

## [GET] /api/v1/documents/
**Tags**: Documents

**Summary**: List Documents

## [GET] /api/v1/documents/download/{file_path}
**Tags**: Documents

**Summary**: Download Document

## [DELETE] /api/v1/documents/{doc_id}
**Tags**: Documents

**Summary**: Delete Document

## [GET] /api/v1/defects/
**Tags**: Defects

**Summary**: List Defects

## [POST] /api/v1/defects/
**Tags**: Defects

**Summary**: Create Defect

## [GET] /api/v1/defects/{defect_id}
**Tags**: Defects

**Summary**: Get Defect

## [PUT] /api/v1/defects/{defect_id}
**Tags**: Defects

**Summary**: Update Defect

## [DELETE] /api/v1/defects/{defect_id}
**Tags**: Defects

**Summary**: Delete Defect

## [POST] /api/v1/ai/generate/test-plan
**Tags**: AI Generation

**Summary**: Generate Test Plan

## [POST] /api/v1/ai/generate/test-cases
**Tags**: AI Generation

**Summary**: Generate Test Case

## [POST] /api/v1/ai/analyze/image
**Tags**: AI Generation

**Summary**: Analyze Image

## [GET] /api/v1/ai/logs
**Tags**: AI Generation

**Summary**: Get Ai Logs

## [GET] /api/v1/models/
**Tags**: Models Catalog

**Summary**: List Models

