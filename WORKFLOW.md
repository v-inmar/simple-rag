# **Agentic Software Development Workflow**

**Version: 1.0**

## **Overview**

**This document defines the software development lifecycle that the AI agent must follow.**

**Each stage has:**

* **An objective.**  
* **Required activities.**  
* **Expected deliverables.**  
* **Human consultation and approval requirements.**  
* **Exit criteria.**

## **Stage 1 — Discovery & Requirements Analysis**

**Objective: Understand the product and define its requirements.**

**Activities:**

* **Analyse product objectives.**  
* **Identify target users.**  
* **Define functional requirements.**  
* **Define non-functional requirements.**  
* **Identify user roles and journeys.**  
* **Identify ambiguities.**

**Deliverables:**

* **PRODUCT\_REQUIREMENTS.md**  
* **USER\_STORIES.md**  
* **ACCEPTANCE\_CRITERIA.md**

**Human review:**

* **Validate product scope.**  
* **Clarify requirements.**  
* **Approve requirements.**

**Exit criteria: Requirements approved.**

## **Stage 2 — Technical Research & Technology Selection**

**Objective: Identify appropriate technologies.**

**Activities:**

* **Research frontend technologies.**  
* **Research backend technologies.**  
* **Evaluate databases.**  
* **Evaluate authentication solutions.**  
* **Evaluate hosting and integrations.**  
* **Identify technical risks.**

**Deliverables:**

* **TECHNICAL\_RESEARCH.md**  
* **TECH\_STACK.md**  
* **DEPENDENCIES.md**

**Human review:**

* **Review recommendations.**  
* **Evaluate alternatives.**  
* **Approve technology selection.**

**Exit criteria: Technology stack approved.**

## **Stage 3 — System Architecture & Technical Design**

**Objective: Define the application architecture.**

**Activities:**

* **Design application architecture.**  
* **Define application components.**  
* **Design database schemas.**  
* **Define API contracts.**  
* **Define security mechanisms.**  
* **Identify architectural risks.**

**Deliverables:**

* **SYSTEM\_ARCHITECTURE.md**  
* **DATABASE\_SCHEMA.md**  
* **API\_SPECIFICATION.md**  
* **ARCHITECTURE\_DECISIONS.md**

**Human review:**

* **Review architecture.**  
* **Review database design.**  
* **Approve technical design.**

**Exit criteria: Architecture approved.**

## **Stage 4 — Development Planning & Task Decomposition**

**Objective: Convert architecture into implementation tasks.**

**Activities:**

* **Identify development modules.**  
* **Break modules into tasks.**  
* **Establish dependencies.**  
* **Define priorities.**  
* **Define task acceptance criteria.**  
* **Define testing requirements.**

**Deliverables:**

* **DEVELOPMENT\_PLAN.md**  
* **TASK\_BACKLOG.md**  
* **Individual task specifications.**

**Human review:**

* **Review task breakdown.**  
* **Approve implementation plan.**

**Exit criteria: Development plan approved.**

## **Stage 5 — Development Environment & Initialization**

**Objective: Prepare the project environment.**

**Activities:**

* **Initialize repository.**  
* **Configure frontend and backend.**  
* **Install dependencies.**  
* **Configure database.**  
* **Configure environment variables.**  
* **Establish Git conventions.**  
* **Configure testing infrastructure.**  
* **Create project-level AI instructions.**

**Deliverables:**

* **Initialized repository.**  
* **Project structure.**  
* **Configuration files.**  
* **AGENTS.md**  
* **README.md**

**Human review:**

* **Review repository structure.**  
* **Verify environment.**  
* **Confirm successful startup.**

**Exit criteria: Development environment operational.**

## **Stage 6 — Feature Implementation**

**Objective: Implement approved functionality.**

**Activities:**

* **Read task specifications.**  
* **Inspect existing code.**  
* **Plan implementation.**  
* **Create or modify code.**  
* **Write tests.**  
* **Execute relevant checks.**  
* **Document implementation.**

**Deliverables:**

* **Source code.**  
* **Database migrations.**  
* **Automated tests.**  
* **Implementation reports.**

**Human review:**

* **Review significant changes.**  
* **Approve architectural deviations.**  
* **Clarify implementation decisions.**

**Exit criteria: Implementation ready for review.**

## **Stage 7 — Code Review & Quality Assurance**

**Objective: Evaluate implementation quality.**

**Activities:**

* **Review code.**  
* **Check architecture.**  
* **Identify bugs.**  
* **Review security.**  
* **Check maintainability.**  
* **Identify missing tests.**

**Deliverables:**

* **CODE\_REVIEW.md**  
* **Review findings.**  
* **Correction records.**

**Human review:**

* **Review critical findings.**  
* **Approve significant changes.**

**Exit criteria: No unresolved critical findings.**

## **Stage 8 — Testing & Validation**

**Objective: Verify application functionality.**

**Activities:**

* **Execute unit tests.**  
* **Execute integration tests.**  
* **Execute API tests.**  
* **Execute end-to-end tests.**  
* **Validate acceptance criteria.**  
* **Execute regression tests.**

**Deliverables:**

* **TEST\_REPORT.md**  
* **Test results.**  
* **Bug reports.**  
* **Validation status.**

**Human review:**

* **Review test coverage.**  
* **Review unresolved defects.**  
* **Approve documented exceptions.**

**Exit criteria: Required validation passed.**

## **Stage 9 — Integration & Build Verification**

**Objective: Verify integrated application functionality.**

**Activities:**

* **Integrate approved changes.**  
* **Resolve conflicts.**  
* **Verify module compatibility.**  
* **Run complete test suite.**  
* **Execute production build.**  
* **Verify application startup.**

**Deliverables:**

* **Integrated application.**  
* **Build artifacts.**  
* **Integration test results.**  
* **BUILD\_REPORT.md**

**Human review:**

* **Review significant conflicts.**  
* **Confirm release readiness.**

**Exit criteria: Integration and build successful.**

## **Stage 10 — Deployment & Release**

**Objective: Deploy the application.**

**Activities:**

* **Prepare deployment configuration.**  
* **Validate production settings.**  
* **Build production artifacts.**  
* **Execute approved migrations.**  
* **Deploy application.**  
* **Configure domain and SSL.**  
* **Verify availability.**

**Deliverables:**

* **Deployed application.**  
* **DEPLOYMENT\_REPORT.md**  
* **RELEASE\_NOTES.md**  
* **Release version.**

**Human review:**

* **Approve production deployment.**  
* **Approve destructive migrations.**  
* **Authorize release.**

**Exit criteria: Deployment successful.**

## **Stage 11 — Post-Deployment Monitoring**

**Objective: Verify production health.**

**Activities:**

* **Monitor availability.**  
* **Analyse logs.**  
* **Monitor API performance.**  
* **Check database connectivity.**  
* **Verify critical user journeys.**  
* **Identify production incidents.**

**Deliverables:**

* **MONITORING\_REPORT.md**  
* **Performance reports.**  
* **Incident reports.**

**Human review:**

* **Review critical incidents.**  
* **Approve production corrections.**  
* **Authorize rollback when necessary.**

**Exit criteria: Production operational.**

## **Stage 12 — Maintenance & Continuous Improvement**

**Objective: Maintain and improve the application.**

**Activities:**

* **Analyse production errors.**  
* **Identify bugs.**  
* **Review dependencies.**  
* **Identify security updates.**  
* **Analyse performance.**  
* **Propose improvements.**  
* **Implement approved changes.**

**Deliverables:**

* **MAINTENANCE\_REPORT.md**  
* **Bug fixes.**  
* **Security updates.**  
* **Improvement proposals.**  
* **Updated documentation.**

**Human review:**

* **Prioritize improvements.**  
* **Approve significant changes.**  
* **Review maintenance activities.**

**Exit criteria: Maintenance activities documented and new tasks recorded.**

## **Continuous Development Cycle**

**New requirements, defects and improvements return to Stage 1 or Stage 4, depending on their nature.**

**All stages must follow `STAGE_TEMPLATES.md`.**

**The agent must maintain progress in `WORKFLOW_STATE.md`.**

&nbsp;

&nbsp;