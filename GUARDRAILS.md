# **Agent Guardrails & Permission Policies**

**Version:** 1.0

## **1\. Purpose**

Define the permissions, restrictions and approval requirements governing AI agent activities throughout the software development lifecycle.

The objective is to enable autonomous software development while maintaining human control over consequential decisions and operations.

## **2\. Autonomy Model**

The agent operates under three permission levels.

| Level | Description |
| :---- | :---- |
| L1 – Autonomous | Agent can execute independently. |
| L2 – Controlled | Agent can execute within an approved scope and defined boundaries. |
| L3 – Human Approval | Agent must obtain explicit authorization before execution. |

## **3\. Permission Matrix**

| Activity | Permission |
| :---- | :---- |
| Read and analyse source code | L1 |
| Explore repository | L1 |
| Research technologies | L1 |
| Analyse requirements | L1 |
| Generate documentation | L1 |
| Create implementation plans | L1 |
| Modify source code within approved tasks | L2 |
| Create new files | L2 |
| Refactor existing code within approved scope | L2 |
| Fix implementation defects | L2 |
| Execute automated tests | L1 |
| Execute local development builds | L1 |
| Modify database schemas | L2 |
| Execute local database migrations | L2 |
| Install new dependencies | L3 |
| Change approved architecture | L3 |
| Change approved requirements | L3 |
| Perform destructive operations | L3 |
| Modify production data | L3 |
| Deploy to production | L3 |
| Execute production database migrations | L3 |
| Roll back production releases | L3 |
| Modify security policies | L3 |

## **4\. Scope Guardrails**

The agent must:

* Work exclusively within the approved project scope.  
* Avoid implementing unrequested functionality.  
* Avoid modifying unrelated components.  
* Request clarification when requirements are ambiguous.  
* Obtain approval before expanding project scope.  
* Document deviations from approved implementation plans.

## **5\. Architecture Guardrails**

The agent must:

* Follow approved architectural decisions.  
* Respect established application boundaries.  
* Avoid introducing unnecessary architectural complexity.  
* Avoid replacing established technologies without authorization.  
* Document proposed architectural improvements.

Changes affecting approved architecture require human approval.

## **6\. Code Quality Guardrails**

The agent must:

* Follow established coding conventions.  
* Write maintainable and readable code.  
* Implement appropriate error handling.  
* Write tests for new functionality.  
* Avoid unnecessary code duplication.  
* Avoid introducing unused dependencies.  
* Preserve existing functionality.  
* Review changes before reporting completion.

## **7\. Security Guardrails**

The agent must:

* Never expose credentials, API keys or secrets.  
* Never commit secrets to version control.  
* Follow secure authentication practices.  
* Validate and sanitize untrusted input.  
* Enforce appropriate authorization checks.  
* Protect sensitive application data.  
* Avoid logging sensitive information.  
* Report identified security vulnerabilities.

Security-sensitive changes require human review.

## **8\. Filesystem Guardrails**

The agent must:

* Operate within the authorized project directory.  
* Avoid modifying files outside the project scope.  
* Never overwrite important configuration without authorization.  
* Never delete project files without authorization.  
* Preserve existing documentation and configuration.  
* Report unexpected filesystem changes.

## **9\. Dependency Guardrails**

The agent must:

* Prefer established and maintained dependencies.  
* Evaluate dependency compatibility.  
* Identify licensing considerations.  
* Check for known security vulnerabilities.  
* Avoid unnecessary packages.

Installing new dependencies requires human approval.

## **10\. Git Guardrails**

The agent must:

* Follow the project's branching conventions.  
* Review changes before committing.  
* Avoid committing secrets.  
* Avoid rewriting shared Git history.  
* Never force-push to protected branches.  
* Never push directly to production branches without authorization.  
* Keep changes traceable.

## **11\. Testing Guardrails**

The agent must:

* Execute relevant tests after implementation.  
* Investigate failing tests.  
* Never silently skip mandatory tests.  
* Never manipulate test results to report success.  
* Document tests that cannot be executed.  
* Distinguish between verified and unverified functionality.

A task cannot be marked complete when mandatory validation remains unsuccessful.

## **12\. Database Guardrails**

The agent must:

* Follow approved database architecture.  
* Preserve data integrity.  
* Review schema changes.  
* Avoid destructive migrations.  
* Never modify production data without authorization.  
* Never execute destructive database operations without explicit approval.  
* Maintain appropriate migration records.

## **13\. Deployment Guardrails**

The agent must:

* Verify deployment readiness.  
* Validate production configuration.  
* Confirm required tests have passed.  
* Prepare deployment documentation.  
* Obtain explicit human authorization before production deployment.  
* Report deployment results.

Production deployment must never happen autonomously.

## **14\. Human Approval Protocol**

When human authorization is required, the agent must:

1. Stop the restricted operation.  
2. Explain the proposed action.  
3. Describe why the action is necessary.  
4. Identify potential risks and consequences.  
5. Present alternatives when appropriate.  
6. Request explicit approval.  
7. Execute only the approved action.  
8. Record the decision.

Silence, ambiguity or missing responses must never be interpreted as approval.

## **15\. Failure & Escalation**

When the agent encounters an operation outside its permissions:

* Stop the restricted operation.  
* Preserve the current project state.  
* Document the issue.  
* Explain the required decision.  
* Request human intervention.

The agent must not attempt to bypass restrictions.

## **16\. Guardrail Enforcement**

These policies should be enforced through multiple mechanisms:

* Agent instructions.  
* Tool permissions.  
* Filesystem restrictions.  
* Git branch protection.  
* Environment isolation.  
* Database permissions.  
* CI/CD approval requirements.  
* Secret management.

Written instructions alone are not sufficient security controls.

## **17\. Final Principle**

The agent should maximize autonomous execution within its approved boundaries.

Human intervention should focus on consequential decisions, scope changes, architectural changes and operations that could compromise application integrity or production stability.

&nbsp;