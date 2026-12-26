# **Stage Execution Templates**

## **Purpose**

This document defines the standard execution procedure for every development stage.

The agent must use these templates to ensure consistent execution, documentation and validation.

## **Standard Stage Template**

Every stage must follow this structure:

### **1\. Objective**

Describe what the stage must accomplish.

### **2\. Input**

Identify required information and artifacts from previous stages.

### **3\. Activities**

List the activities the agent must perform.

### **4\. Deliverables**

Identify the documents, code or other artifacts that must be produced.

### **5\. Validation**

Define how the agent verifies the results.

### **6\. Human Consultation**

Identify decisions requiring human input.

### **7\. Human Approval**

Identify whether explicit approval is required before proceeding.

### **8\. Exit Criteria**

Define the conditions necessary to complete the stage.

---

# **Stage-Specific Execution Requirements**

## **Stage 1: Discovery & Requirements Analysis**

**Input:** Initial product idea or development objective.

**Execution:**

* Analyse the product objective.  
* Identify users and use cases.  
* Define functional requirements.  
* Define non-functional requirements.  
* Identify ambiguities.  
* Ask clarifying questions when necessary.

**Deliverables:**

* PRODUCT\_REQUIREMENTS.md  
* USER\_STORIES.md  
* ACCEPTANCE\_CRITERIA.md

**Validation:**

* Check requirements for completeness.  
* Check for contradictions.  
* Verify acceptance criteria are measurable.

**Human approval:** Mandatory.

**Exit:** Requirements approved.

---

## **Stage 2: Technical Research & Technology Selection**

**Input:** Approved requirements.

**Execution:**

* Research relevant technologies.  
* Compare alternatives.  
* Evaluate compatibility.  
* Evaluate costs and maintenance.  
* Document technical risks.

**Deliverables:**

* TECHNICAL\_RESEARCH.md  
* TECH\_STACK.md  
* DEPENDENCIES.md

**Validation:**

* Check technology compatibility.  
* Verify recommendations against requirements.  
* Identify unsupported assumptions.

**Human approval:** Mandatory.

**Exit:** Technology selection approved.

---

## **Stage 3: System Architecture & Technical Design**

**Input:** Approved requirements and technology stack.

**Execution:**

* Design system architecture.  
* Define application modules.  
* Design database schemas.  
* Define API contracts.  
* Define authorization mechanisms.  
* Document architectural decisions.

**Deliverables:**

* SYSTEM\_ARCHITECTURE.md  
* DATABASE\_SCHEMA.md  
* API\_SPECIFICATION.md  
* ARCHITECTURE\_DECISIONS.md

**Validation:**

* Check architectural consistency.  
* Verify component responsibilities.  
* Check database relationships.  
* Review security considerations.

**Human approval:** Mandatory.

**Exit:** Architecture approved.

---

## **Stage 4: Development Planning**

**Input:** Approved technical architecture.

**Execution:**

* Decompose development into tasks.  
* Define task dependencies.  
* Prioritize implementation.  
* Define task acceptance criteria.  
* Establish testing requirements.

**Deliverables:**

* DEVELOPMENT\_PLAN.md  
* TASK\_BACKLOG.md  
* Individual task specifications.

**Validation:**

* Check task completeness.  
* Check dependencies.  
* Verify tasks are implementable.

**Human approval:** Mandatory.

**Exit:** Development plan approved.

---

## **Stage 5: Project Initialization**

**Input:** Approved development plan.

**Execution:**

* Initialize repository.  
* Configure development tools.  
* Install dependencies.  
* Configure database.  
* Establish testing infrastructure.  
* Create AI project instructions.

**Deliverables:**

* Repository structure.  
* Configuration files.  
* AGENTS.md  
* README.md

**Validation:**

* Run application.  
* Execute initial build.  
* Verify database connectivity.  
* Run initial tests.

**Human approval:** Required before accepting the environment as ready.

**Exit:** Development environment operational.

---

## **Stage 6: Implementation**

**Input:** Approved development task.

**Execution:**

1. Read task specification.  
2. Inspect relevant code.  
3. Identify implementation approach.  
4. Implement changes.  
5. Write tests.  
6. Execute checks.  
7. Document modifications.

**Deliverables:**

* Source code.  
* Tests.  
* Database migrations where necessary.  
* Implementation report.

**Validation:**

* Verify acceptance criteria.  
* Execute relevant tests.  
* Check for unrelated changes.

**Human approval:** Required for changes outside approved scope.

**Exit:** Implementation complete and ready for review.

---

## **Stage 7: Code Review**

**Input:** Implemented code and task requirements.

**Execution:**

* Inspect changed files.  
* Review correctness.  
* Check architecture.  
* Review security.  
* Check maintainability.  
* Identify defects.

**Deliverables:**

* CODE\_REVIEW.md  
* Findings.  
* Required corrections.

**Validation:**

* Confirm findings are supported by evidence.  
* Verify critical issues are resolved.

**Human approval:** Required for critical or disputed findings.

**Exit:** Review passed.

---

## **Stage 8: Testing & Validation**

**Input:** Reviewed implementation.

**Execution:**

* Execute unit tests.  
* Execute integration tests.  
* Execute API tests.  
* Execute end-to-end tests.  
* Validate acceptance criteria.  
* Analyse failures.

**Deliverables:**

* TEST\_REPORT.md  
* Test results.  
* Bug reports.

**Validation:**

* Confirm test execution.  
* Check failures.  
* Verify acceptance criteria.

**Human approval:** Required for accepting exceptions to testing requirements.

**Exit:** Required tests passed.

---

## **Stage 9: Integration & Build**

**Input:** Reviewed and tested changes.

**Execution:**

* Integrate approved changes.  
* Resolve conflicts.  
* Execute complete test suite.  
* Build application.  
* Verify application startup.

**Deliverables:**

* Integrated code.  
* Build artifacts.  
* BUILD\_REPORT.md

**Validation:**

* Verify successful build.  
* Verify integration tests.  
* Check for regressions.

**Human approval:** Required for significant integration decisions.

**Exit:** Integration successful.

---

## **Stage 10: Deployment**

**Input:** Approved release candidate.

**Execution:**

* Prepare deployment.  
* Validate configuration.  
* Build production artifacts.  
* Execute migrations.  
* Deploy application.  
* Verify availability.

**Deliverables:**

* DEPLOYMENT\_REPORT.md  
* RELEASE\_NOTES.md  
* Release version.

**Validation:**

* Check deployment status.  
* Verify application availability.  
* Verify critical functionality.

**Human approval:** Mandatory before production deployment.

**Exit:** Deployment successful.

---

## **Stage 11: Post-Deployment Monitoring**

**Input:** Deployed application.

**Execution:**

* Monitor application.  
* Analyse logs.  
* Check performance.  
* Verify critical user journeys.  
* Identify production issues.

**Deliverables:**

* MONITORING\_REPORT.md  
* Incident reports.  
* Performance reports.

**Validation:**

* Verify application health.  
* Identify unresolved incidents.  
* Confirm corrective actions.

**Human approval:** Mandatory for production-impacting corrective actions.

**Exit:** Application operational.

---

## **Stage 12: Maintenance**

**Input:** Production monitoring and new development requests.

**Execution:**

* Analyse issues.  
* Identify improvements.  
* Review dependencies.  
* Evaluate security updates.  
* Propose maintenance tasks.  
* Implement approved changes.

**Deliverables:**

* MAINTENANCE\_REPORT.md  
* Improvement proposals.  
* Bug fixes.  
* Updated documentation.

**Validation:**

* Verify maintenance changes.  
* Execute relevant tests.  
* Update development backlog.

**Human approval:** Required for significant changes.

**Exit:** Maintenance activities documented and follow-up tasks recorded.

---

# **Universal Stage Completion Report**

At the end of every stage, the agent must provide:

| Field | Description |
| :---- | :---- |
| Stage | Stage identifier and name |
| Status | Pending / In Progress / Blocked / Review / Approved / Complete |
| Activities | Activities performed |
| Deliverables | Files and artifacts generated |
| Validation | Checks performed and results |
| Issues | Outstanding problems |
| Human decisions | Decisions requiring input |
| Next stage | Proposed next stage |

The agent must update `WORKFLOW_STATE.md` before transitioning to another stage.

&nbsp;