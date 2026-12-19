# ClarityFlow

### AI Requirements Engineering & Scope Governance Platform

**From messy client messages to evidence-backed, reviewable project
briefs.**

ClarityFlow is an AI-assisted requirements engineering and project scope
management platform that transforms scattered client notes, emails,
messages, and documents into structured, evidence-backed project
requirements.

It helps freelancers, software agencies, business analysts, project
managers, and development teams identify unclear requirements, detect
contradictions across documents, generate clarification questions,
record client decisions, maintain approved scope versions, and evaluate
the impact of new requests.

## Table of Contents

-   [Problem Statement](#problem-statement)
-   [Our Solution](#our-solution)
-   [Project Objectives](#project-objectives)
-   [Key Features](#key-features)
-   [Three Major Round 3
    Improvements](#three-major-round-3-improvements)
-   [How ClarityFlow Works](#how-clarityflow-works)
-   [Requirements Classification](#requirements-classification)
-   [Technology Stack](#technology-stack)
-   [System Architecture](#system-architecture)
-   [Project Structure](#project-structure)
-   [Getting Started](#getting-started)
-   [Optional LLM Configuration](#optional-llm-configuration)
-   [How to Use the Application](#how-to-use-the-application)
-   [QuickBite Demo Scenario](#quickbite-demo-scenario)
-   [Testing and Quality Assurance](#testing-and-quality-assurance)
-   [Deployment](#deployment)
-   [Data and Privacy](#data-and-privacy)
-   [Current Limitations](#current-limitations)
-   [Future Enhancements](#future-enhancements)
-   [Expected Impact](#expected-impact)
-   [Contributing](#contributing)
-   [Team](#team)
-   [License](#license)

------------------------------------------------------------------------

## Problem Statement

Software projects frequently begin with incomplete or unclear client
instructions. Project information is often distributed across emails,
chat messages, PDFs, spreadsheets, meeting notes, and other documents.

This creates several challenges:

1.  **Ambiguous Requirements:** Words such as "fast", "modern",
    "simple", and "user-friendly" do not explain exactly what the
    development team needs to build or how the result should be tested.
2.  **Missing Information:** Essential details such as user roles,
    integrations, security expectations, budget, and deadlines may not
    be specified.
3.  **Conflicting Instructions:** Different client messages or documents
    may contain contradictory requirements.
4.  **Unresolved Client Decisions:** Development teams may not receive
    clear answers to important questions before implementation begins.
5.  **Uncontrolled Scope Changes:** New requests may be introduced after
    the project scope has been agreed upon.
6.  **Poor Traceability:** Teams may struggle to connect requirements
    with their original sources, clarification answers, approvals, and
    delivery items.
7.  **Incorrect Estimation:** Missing information and unexpected changes
    can affect project cost, effort, and delivery schedules.

Without a structured requirements process, teams risk building the wrong
product, repeating work, missing deadlines, and having disagreements
about what was originally agreed.

## Our Solution

ClarityFlow provides a structured workspace for transforming scattered
client communication into organised, reviewable project requirements.

The platform helps teams:

-   Bring client messages and supported documents into one project
    workspace.
-   Extract and organise individual requirement candidates.
-   Distinguish confirmed requirements from unclear, missing, and
    assumed information.
-   Preserve original source evidence for requirements.
-   Compare multiple documents and identify contradictory instructions.
-   Generate prioritised clarification questions.
-   Record client answers and approval or rejection decisions.
-   Maintain approved scope baselines and version history.
-   Compare incoming requests against previously approved scope.
-   Estimate additional effort, cost, and schedule impact.
-   Prepare structured project handoff information.

ClarityFlow follows a human-in-the-loop approach. AI-generated
suggestions and automated analysis support project teams; they do not
silently replace client decisions or human approval.

## Project Objectives

-   Reduce misunderstandings between clients and development teams.
-   Make unclear and incomplete requirements easier to identify.
-   Preserve evidence behind extracted requirements.
-   Detect contradictions across different project sources.
-   Prioritise important clarification questions.
-   Record client decisions and approvals.
-   Maintain a clear history of approved project scope.
-   Identify potential scope creep before additional work begins.
-   Improve effort, cost, and schedule estimation.
-   Make project handoffs more transparent and reliable.

------------------------------------------------------------------------

## Key Features

### 1. Project Workspace

Create and manage project workspaces in one place. Each project can
organise client inputs, requirements, conflicts, clarification
questions, scope information, decisions, and handoff details.

### 2. Multi-Format Client Input

Bring client information into the workflow through written requests and
supported document formats. The prototype includes common text and
structured formats, with browser-side PDF and DOCX extraction support
where the required libraries are available.

### 3. Evidence-Linked Requirements

Organise extracted requirement candidates while retaining original
source quotations or references where available. Reviewers can
understand why a requirement was identified and verify it against the
original client communication.

### 4. Requirement Classification

Classify extracted information into five review categories:

-   **Confirmed:** Explicitly stated and supported by source evidence.
-   **Unclear:** Present in the source but ambiguous or incomplete.
-   **Missing:** Essential project information has not been supplied.
-   **Proposed Assumption:** A possible interpretation or recommendation
    that is not confirmed.
-   **Not Applicable:** Reviewed and explicitly ruled out.

### 5. Ambiguity Detection

Identify vague or incomplete statements that need clarification, such as
"the application should be fast", "the interface should be modern", or
"the platform should be easy to use". These expectations need measurable
details before they can be implemented and verified.

### 6. Cross-Document Conflict Detection

Compare client statements across multiple documents and identify
contradictory instructions. The conflict review shows which statements
disagree, where they came from, why they conflict, and what needs to be
clarified.

### 7. Smart Clarification Engine

Prepare prioritised questions based on missing, unclear, and conflicting
requirements. Questions can cover functionality, integrations, design,
technical expectations, budget, and timeline.

### 8. Client Decision and Approval Tracking

Record client responses and track whether proposed requirement wording
has been approved or rejected. An answer explains what the client wants;
approval records acceptance of the agreed requirement wording.

### 9. Approved Scope Baseline

Maintain an approved version of project requirements as the reference
point for future changes. A draft baseline must not be treated as
client-approved until the appropriate approval has been recorded.

### 10. Scope Creep Detection

Compare new client requests against the approved project baseline and
identify existing scope, new scope, modified requirements, removed
requirements, and requests needing clarification.

### 11. Change Impact Analysis

Evaluate the potential impact of new requests on additional development
effort, estimated cost, working days, delivery schedule, and project
planning. Estimates are preliminary and should be reviewed before a
delivery commitment is made.

### 12. Scope Version History

Maintain versions of the approved scope so teams can understand what
changed between releases. For example, V1.0 is the original approved
scope and V1.1 is the updated scope after a change is reviewed and
approved.

### 13. Project Handoff and Export

Prepare organised project information for the next freelancer,
developer, or project team. Handoff information includes source
evidence, approved requirements, open questions, scope versions, and
additional change estimates. The prototype provides downloadable HTML,
CSV, and JSON handoff outputs, depending on the selected export option.

------------------------------------------------------------------------

## Three Major Round 3 Improvements

ClarityFlow's Round 3 development focuses on three improvements that
strengthen the requirements engineering and scope governance workflow.

### 1. Cross-Document Conflict Detection and Evidence Traceability

**Problem:** Different client messages may contain contradictory
instructions for the same project.

**Solution:** Compare individual claims across sources and identify
conflicts while preserving the original client wording.

Key capabilities:

-   Compare requirements across multiple client documents.
-   Identify contradictory instructions.
-   Display exact original statements.
-   Associate conflicting statements with their source.
-   Explain why the instructions conflict.
-   Identify the next clarification action.
-   Keep conflicts available for human review.

**Example**

Initial client brief:

> We do not want third-party integrations in the first version.

Later founder update:

> Please integrate Stripe payments and Google login for faster checkout.

ClarityFlow identifies the disagreement and highlights the need to
confirm which integrations are permitted.

**Expected outcome:** Teams can review conflicts using original evidence
rather than relying on assumptions.

### 2. Smart Clarification Engine and Interactive Client Decision Workflow

**Problem:** Development teams cannot reliably plan or estimate work
when important client decisions remain unanswered.

**Solution:** Generate prioritised clarification questions and provide a
structured way to record client responses and decisions.

Key capabilities:

-   Identify unclear and missing requirements.
-   Generate relevant clarification questions.
-   Prioritise questions based on project impact.
-   Connect questions to the relevant requirement or conflict.
-   Record client answers.
-   Support approval or rejection of requirement wording.
-   Maintain decision history with timestamps.
-   Allow rejected wording to be revised and reviewed again.

**Example questions:**

-   Should Stripe be included?
-   Should Google login be included?
-   Should both integrations be excluded?
-   What alternative payment method should be used if Stripe is not
    approved?

**Expected outcome:** Important client decisions become easier to review
and track before development proceeds.

### 3. Approved Scope Baseline and Scope Creep Impact Analysis

**Problem:** New client requests can introduce additional work after the
original project scope has been agreed.

**Solution:** Compare incoming requests against an approved scope
version and estimate the potential impact of additional work.

Key capabilities:

-   Create an approved scope baseline.
-   Maintain version history.
-   Compare new requests against approved requirements.
-   Identify new, modified, and removed scope.
-   Estimate additional effort.
-   Calculate potential cost impact.
-   Estimate additional working days.
-   Record approved changes in a subsequent scope version.

**Example**

  Item                            Value
  ------------------------------- -----------------------------------
  Approved scope                  V1.0
  Incoming request                Add Google and Apple social login
  Classification                  New Scope
  Illustrative smaller estimate   12 hours
  Illustrative larger estimate    18 hours
  Hourly rate                     \$95
  Smaller estimate                \$1,140
  Larger estimate                 \$1,710
  Additional effort               6 hours
  Additional cost                 \$570
  Version after approval          V1.1

The example uses six working hours per day. The larger estimate adds one
working day. These values are illustrative sample estimates, not
guaranteed development costs or delivery commitments.

**Expected outcome:** Teams can understand the potential consequences of
new requests before accepting changes to the project scope.

------------------------------------------------------------------------

## How ClarityFlow Works

  -----------------------------------------------------------------------
  Step                    Stage                   Description
  ----------------------- ----------------------- -----------------------
  1                       Client Intake           Create a project and
                                                  add client messages or
                                                  supported documents.

  2                       Source Structuring      Organise the supplied
                                                  information and retain
                                                  source references.

  3                       Requirements Analysis   Identify individual
                                                  requirements and
                                                  classify their status.

  4                       Conflict Detection      Compare multiple
                                                  sources and highlight
                                                  contradictory
                                                  statements.

  5                       Clarification           Generate prioritised
                                                  questions for missing
                                                  or unclear information.

  6                       Client Decisions        Record answers,
                                                  approvals, and
                                                  rejections.

  7                       Scope Baseline          Maintain the reviewed
                                                  and approved scope
                                                  version.

  8                       Change Impact           Compare new requests
                                                  against the approved
                                                  baseline.

  9                       Estimation              Review additional
                                                  effort, cost, and
                                                  schedule impact.

  10                      Handoff                 Prepare a structured
                                                  project handoff for
                                                  development.
  -----------------------------------------------------------------------

### Workflow Overview

``` text
          CLIENT INPUTS
        Messages and Documents
                 |
                 v
          CLIENT INTAKE
                 |
                 v
        SOURCE STRUCTURING
                 |
                 v
       REQUIREMENTS ANALYSIS
                 |
                 v
    REQUIREMENT CLASSIFICATION
                 |
                 v
    CONFLICT AND EVIDENCE REVIEW
                 |
                 v
      CLARIFICATION QUESTIONS
                 |
                 v
       CLIENT DECISIONS
        Answer / Approve / Reject
                 |
                 v
        APPROVED SCOPE
            BASELINE
                 |
                 v
       NEW REQUEST ANALYSIS
                 |
                 v
        SCOPE COMPARISON
                 |
                 v
       CHANGE IMPACT ANALYSIS
       Effort / Cost / Schedule
                 |
                 v
          SCOPE VERSION
                 |
                 v
        PROJECT HANDOFF
```

## Requirements Classification

  -----------------------------------------------------------------------
  Category                Meaning                 Suggested Action
  ----------------------- ----------------------- -----------------------
  Confirmed               Explicitly stated by    Review and retain
                          the client and          evidence.
                          supported by source     
                          evidence.               

  Unclear                 Present in the source   Ask the client for
                          but ambiguous or        clarification.
                          incomplete.             

  Missing                 Essential project       Identify the
                          information has not     information needed.
                          been supplied.          

  Proposed Assumption     A possible              Obtain review and
                          interpretation or       approval.
                          recommendation that is  
                          not confirmed.          

  Not Applicable          Reviewed and explicitly Record the reason.
                          ruled out.              
  -----------------------------------------------------------------------

### Mandatory Validation Rules

-   AI suggestions must never be silently promoted to Confirmed.
-   Missing information must remain unresolved until an authorised
    person supplies or confirms it.
-   Conflicting source statements must be surfaced for review.
-   A clarification answer must not automatically count as approval.
-   A draft scope baseline must not automatically become an approved
    baseline.
-   Rejected requirements must remain outside the approved scope.

## Cross-Document Conflict Detection

ClarityFlow compares individual claims across sources to help identify
contradictions.

### Conflict Review Process

1.  Read the original client statements.
2.  Identify the requirements represented by each statement.
3.  Compare the statements within the context of the same project and
    release.
4.  Identify the disagreement.
5.  Display the source evidence.
6.  Prepare a clarification question.
7.  Record the client decision.
8.  Update the relevant requirement after review.

  -----------------------------------------------------------------------
  Source                  Client Statement        Interpretation
  ----------------------- ----------------------- -----------------------
  Initial brief           No third-party          External integrations
                          integrations in V1.     are restricted.

  Founder update          Integrate Stripe        External services are
                          payments and Google     requested.
                          login.                  
  -----------------------------------------------------------------------

**Conflict:** The instructions cannot both be followed as written for
the same release.

**Next action:** Ask the client whether an exception should be made for
Stripe, Google login, both, or neither.

ClarityFlow does not treat an automated conflict result as a final
client decision.

## Smart Clarification and Client Decisions

### Clarification Priorities

  -----------------------------------------------------------------------
  Area                    Question                Why It Matters
  ----------------------- ----------------------- -----------------------
  Integrations            Which external services Resolves the main
                          are allowed?            conflict.

  Checkout                Which payment provider  Determines payment
                          should be used?         implementation.

  Sign-in                 Should Google login be  Determines
                          included?               authentication
                                                  requirements.

  Estimation              Which integrations      Helps calculate project
                          belong in the approved  effort.
                          scope?                  
  -----------------------------------------------------------------------

### Decision Workflow

``` text
Open Clarification
        |
        v
Client Reviews Question
        |
        v
Client Provides Answer
        |
        v
Team Reviews Wording
        |
        v
    Approved?
      /    \
    Yes     No
     |       |
     v       v
Record    Revise Wording
Decision      |
     |        v
     |    Ask Again
     |
     v
Update Requirement
```

The answer, approval status, and decision history should remain
distinguishable.

## Approved Scope and Change Impact Analysis

The approved scope baseline acts as a reference point for evaluating
future requests.

### Scope Versioning

  Version       Description
  ------------- ----------------------------------------------------------
  V1.0          Original approved project scope.
  New Request   Additional or modified client requirement.
  V1.1          Updated scope after the change is reviewed and approved.

### Change Assessment

When a new request arrives, ClarityFlow helps the team determine:

-   Is the functionality already included?
-   Does the request modify an existing requirement?
-   Does it introduce new functionality?
-   Does it contradict the approved baseline?
-   Is additional clarification required?
-   What additional effort might be necessary?
-   What is the potential cost and schedule impact?

### Illustrative Cost Calculation

\[ `\text{Estimated Cost}`{=tex} = `\text{Estimated Hours}`{=tex}
`\times `{=tex}`\text{Hourly Rate}`{=tex} \]

  Calculation            Result
  ------------------- ---------
  12 hours × \$95       \$1,140
  18 hours × \$95       \$1,710
  Difference              \$570
  Additional effort     6 hours

At six working hours per day, the examples represent two and three
working days respectively. All estimates require review and should not
be treated as final quotations.

------------------------------------------------------------------------

## Technology Stack

  -----------------------------------------------------------------------
  Technology                          Purpose
  ----------------------------------- -----------------------------------
  HTML5                               Standalone application structure

  CSS                                 Interface styling

  Tailwind CSS                        Layout and styling utilities

  JavaScript                          Browser interactions and workflow
                                      logic

  Python                              Backend and analysis services

  FastAPI                             Backend API framework

  SQLite                              Isolated API test data

  Pydantic / Request Schemas          Input validation

  Pytest                              Automated testing

  PDF.js                              Browser-side PDF extraction support

  Mammoth.js                          Browser-side DOCX extraction
                                      support

  Lucide                              Interface icons

  React and TypeScript                Frontend source architecture
                                      present in the repository scaffold
  -----------------------------------------------------------------------

### Analysis Approach

The standalone browser demonstration uses local application logic and
sample data.

The repository also describes an optional backend LLM service using
OpenAI-compatible chat completion APIs, with support for configurable
providers such as Groq and xAI and a rule-based fallback.

The standalone browser demo and the FastAPI backend use separate data.
The presence of an LLM-capable backend module does not mean that the
browser demo is automatically connected to a live AI service.

## System Architecture

### 1. Frontend -- Browser Workspace

**Location:** `frontend/index.html`

The standalone browser demo provides the QuickBite workflow and allows
users to create and review projects, add client information, review
requirements, inspect conflicts and evidence, track clarification
questions, review scope changes, and prepare handoff exports.

The standalone demo can be opened without starting the FastAPI server.

### 2. Backend -- FastAPI Service

**Main entry point:** `backend/app/main.py`

**API routes:** `backend/app/api/routes.py`

  Endpoint                Purpose
  ----------------------- --------------------------
  `/api/v1/health`        API health check.
  `/api/v1/analyze`       Requirements analysis.
  `/api/v1/scope-check`   Scope change assessment.

The backend also includes request validation and static frontend
mounting.

### 3. AI Pipeline and Deterministic Guardrails

**Pipeline:** `ai/pipeline.py`

**Services:** `ai/services/`

The documented architecture includes:

-   LLM-based requirement extraction through an OpenAI-compatible
    service.
-   Rule-based fallback when the model is unavailable or unconfigured.
-   Source evidence verification.
-   Automatic downgrade of unsupported Confirmed claims to Proposed
    Assumption.
-   Vague-term classification checks.
-   Deterministic conflict detection for budgets, calendar dates,
    durations, and feature contradictions.

The guardrails are intended to reduce unsupported conclusions and
preserve evidence-based requirement classification.

### Architecture Overview

``` text
              CLIENT / USER
                    |
                    v
          CLARITYFLOW WORKSPACE
           frontend/index.html
                    |
                    v
              FASTAPI SERVER
                    |
          +---------+---------+
          |                   |
          v                   v
     API ROUTES          STATIC FILES
          |
          v
      AI PIPELINE
          |
     +----+----------------+
     |                     |
     v                     v
  LLM SERVICE        RULE-BASED LOGIC
     |                     |
     +----------+----------+
                |
                v
       DETERMINISTIC GUARDRAILS
                |
                v
      EVIDENCE AND CONFLICT CHECKS
                |
                v
        STRUCTURED RESULTS
```

This diagram describes the repository's backend architecture. It does
not imply that every component is connected to the standalone browser
demonstration.

## Project Structure

The repository includes the following main areas. The tree represents
the intended modular organisation; the exact files present in the
repository may vary.

``` text
ClarityFlow-TryHackingMe/
│
├── frontend/
│   ├── index.html
│   └── src/
│       ├── components/
│       ├── pages/
│       ├── services/
│       └── styles/
│
├── backend/
│   ├── app/
│   │   ├── main.py
│   │   ├── api/
│   │   │   └── routes.py
│   │   ├── core/
│   │   ├── schemas/
│   │   └── services/
│   │
│   └── requirements.txt
│
├── ai/
│   ├── pipeline.py
│   └── services/
│       ├── llm_service.py
│       ├── classification.py
│       └── conflict_detection.py
│
├── docs/
│
├── tests/
│   └── test_round3_suite.py
│
├── .env.example
├── .gitignore
├── LICENSE
└── README.md
```

------------------------------------------------------------------------

## Getting Started

### Prerequisites

-   Python 3.10 or later.
-   pip.
-   Git.
-   A modern web browser.
-   An internet connection if external browser libraries or a live LLM
    provider are required.

### 1. Clone the Repository

``` bash
git clone https://github.com/SVMoniss/ClarityFlow-TryHackingMe.git
cd ClarityFlow-TryHackingMe
```

### 2. Create a Virtual Environment

**Windows PowerShell**

``` powershell
py -m venv .venv
.\.venv\Scripts\Activate.ps1
```

**macOS / Linux**

``` bash
python3 -m venv .venv
source .venv/bin/activate
```

### 3. Install Backend Dependencies

``` bash
pip install -r backend/requirements.txt
```

### 4. Configure Environment Variables

**Windows PowerShell**

``` powershell
Copy-Item .env.example .env
```

**macOS / Linux**

``` bash
cp .env.example .env
```

### 5. Run the Standalone Browser Demo

Open:

``` text
frontend/index.html
```

The standalone browser demo does not require the FastAPI server.

### 6. Start the FastAPI Backend

From the repository root:

``` bash
uvicorn backend.app.main:app --reload --port 8000
```

Open the API documentation:

``` text
http://127.0.0.1:8000/docs
```

Check the API health endpoint:

``` text
http://127.0.0.1:8000/api/v1/health
```

### 7. Run the Round 3 Test Suite

Open another terminal, activate the same virtual environment, and run:

``` bash
pytest -v tests/test_round3_suite.py
```

To run the complete available test suite:

``` bash
pytest -v
```

------------------------------------------------------------------------

## Optional LLM Configuration

The backend architecture supports configurable OpenAI-compatible chat
completion providers.

For Groq:

**Windows PowerShell**

``` powershell
$env:LLM_API_KEY="your_groq_api_key"
$env:LLM_PROVIDER="groq"
```

**macOS / Linux**

``` bash
export LLM_API_KEY="your_groq_api_key"
export LLM_PROVIDER="groq"
```

For xAI:

``` bash
export LLM_API_KEY="your_xai_api_key"
export LLM_PROVIDER="xai"
```

Optional configuration:

  Variable         Purpose
  ---------------- -----------------------------------------------------
  `LLM_API_KEY`    Provider API key.
  `LLM_PROVIDER`   Provider selection: `groq`, `xai`, or `rule_based`.
  `LLM_MODEL`      Optional model override.
  `LLM_BASE_URL`   Optional OpenAI-compatible endpoint.
  `CORS_ORIGINS`   Optional comma-separated allowed origins.

Documented default models:

-   Groq: `llama-3.3-70b-versatile`
-   xAI: `grok-3-mini`

Leave the API key unset to use the configured rule-based fallback.

**Security:** Never commit real API keys or secrets to GitHub. Keep them
in environment variables or an appropriately protected environment
configuration.

## How to Use the Application

1.  Open the ClarityFlow workspace.
2.  Create a new project.
3.  Enter the project details.
4.  Add client messages or supported source documents.
5.  Run the requirements analysis.
6.  Review extracted requirement candidates.
7.  Check Confirmed, Unclear, Missing, Proposed Assumption, and Not
    Applicable classifications.
8.  Open the conflict review and inspect original source statements.
9.  Review prioritised clarification questions.
10. Record client answers and approval or rejection decisions.
11. Review the proposed scope baseline.
12. Compare incoming requests against the approved scope.
13. Inspect additional effort, cost, and schedule estimates.
14. Prepare the project handoff and export the available reports.

Always review the results before treating them as official project
requirements or client-approved decisions.

------------------------------------------------------------------------

## QuickBite Demo Scenario

The final Round 3 demonstration uses **QuickBite's First Release**, a
food delivery application.

Two client messages give the development team different instructions for
the same release.

### Initial Client Brief

> We do not want third-party integrations in the first version.

### Founder Update

> Please integrate Stripe payments and Google login for faster checkout.

### The Conflict

The initial brief restricts third-party integrations, while the later
update requests Stripe payments and Google login. Both instructions
cannot be followed as written for the same release.

### What ClarityFlow Demonstrates

1.  **Cross-Document Conflict Detection:** Compare both original
    statements and show why they contradict one another.
2.  **Requirement Classification:** Keep uncertain integration decisions
    open rather than treating them as confirmed.
3.  **Clarification Priorities:** Ask the client whether Stripe, Google
    login, both, or neither are allowed.
4.  **Client Decisions and Approval:** Record the client's answer
    separately from approval of the final requirement wording.
5.  **Scope Management:** Use the reviewed requirements to prepare the
    approved project scope.
6.  **Change Impact Analysis:** Compare later requests against the
    approved baseline and estimate potential additional effort and cost.

### Separate Scope Versioning Test

A separate API test scenario uses the incoming request:

> Add Google and Apple social login.

The expected test behaviour is:

-   Compare the request with approved version V1.0.
-   Classify it as New Scope.
-   Produce a positive effort estimate.
-   After approval, record a new version V1.1 containing one additional
    requirement.

This scenario uses separate test data from the QuickBite browser
demonstration.

### Demo Objective

Show how ClarityFlow moves from conflicting client instructions to
evidence-backed requirements, clarification, client decisions, approved
scope, and change impact review.

------------------------------------------------------------------------

## Testing and Quality Assurance

The Round 3 test suite defines expected behaviour for several important
backend scenarios.

  -----------------------------------------------------------------------
  Test Area                           Expected Behaviour
  ----------------------------------- -----------------------------------
  Invalid Project Input               API should return HTTP 422 when
                                      project input fails validation.

  Invalid Document                    API should return HTTP 400 for the
                                      invalid document case.

  New Scope                           A new login request should produce
                                      a positive effort estimate.

  Version Comparison                  An approved new requirement should
                                      produce version V1.1.

  Page Refresh                        Verify that saved browser answers
                                      persist after refresh.

  Repeated Submission                 Verify that repeated submissions do
                                      not create duplicate changes.

  Client Rejection                    Verify that rejected requests
                                      remain outside approved scope.

  Hosted Workflow                     Verify the complete public
                                      application journey.
  -----------------------------------------------------------------------

The test suite defines expected results. The existence of a test does
not by itself establish that it has passed. Browser and hosted workflow
checks should be performed against the actual running application.

------------------------------------------------------------------------

## Deployment

ClarityFlow's documented FastAPI architecture can be deployed as a
Python web service.

### Render Deployment

Create a Python Web Service using the GitHub repository.

**Build Command**

``` bash
pip install -r backend/requirements.txt
```

**Start Command**

``` bash
uvicorn backend.app.main:app --host 0.0.0.0 --port $PORT
```

### Environment Variables

  -----------------------------------------------------------------------
  Variable                            Description
  ----------------------------------- -----------------------------------
  `LLM_API_KEY`                       Optional Groq or xAI API key.

  `LLM_PROVIDER`                      Select the configured LLM provider
                                      or rule-based fallback.

  `LLM_MODEL`                         Optional model override.

  `LLM_BASE_URL`                      Optional custom OpenAI-compatible
                                      endpoint.

  `CORS_ORIGINS`                      Allowed frontend origins.
  -----------------------------------------------------------------------

If no LLM API key is configured, the documented backend architecture
supports rule-based fallback.

After deployment, verify:

-   The application root URL.
-   The API health endpoint.
-   The API documentation.
-   The analysis endpoint.
-   The scope-check endpoint.
-   The complete user workflow.

**Deployment note:** The standalone browser demo and backend use
separate data. A deployment should not be described as a fully
integrated production system until the actual end-to-end connection,
persistence, and user workflow have been verified.

------------------------------------------------------------------------

## Data and Privacy

The standalone browser prototype uses browser local storage for project
information.

-   Data is associated with the browser profile used for the
    demonstration.
-   Clearing browser storage may remove saved prototype data.
-   Data is not automatically synchronised between devices or browsers.
-   The standalone demo does not provide a production account system or
    central server-side database.
-   The backend's isolated SQLite test data is separate from the browser
    demo.
-   Real client passwords, API keys, private keys, and confidential
    business information should not be entered into a public hackathon
    demonstration.

The current prototype should not be considered a complete enterprise
security or data-governance solution.

------------------------------------------------------------------------

## Current Limitations

ClarityFlow is an evolving hackathon project.

1.  The standalone browser demo and FastAPI backend use separate data.
2.  A portal link alone cannot establish the identity of the person
    making a client decision.
3.  Rule-based analysis may miss unfamiliar wording or complex context.
4.  Automated conflict detection may produce false positives or miss
    some contradictions.
5.  Effort and cost estimates are preliminary and require human review.
6.  A draft baseline must not be treated as actual client approval.
7.  The complete hosted workflow requires end-to-end verification.
8.  Browser persistence, repeated submission, and rejected-decision
    scenarios require additional verification.
9.  The optional LLM configuration does not mean that the standalone
    browser demo is connected to a live model.
10. Authentication, persistent PostgreSQL workspace storage, and
    production-grade access controls remain future improvements.

Human review remains essential before requirements, conflict
resolutions, and scope changes become official project decisions.

------------------------------------------------------------------------

## Future Enhancements

### 1. Workspace Authentication and PostgreSQL Storage

-   Introduce authenticated user accounts.
-   Add persistent PostgreSQL workspace storage.
-   Implement project-level permissions.
-   Prevent one workspace from accessing another team's projects.
-   Improve data persistence and backup capabilities.

### 2. Optional Gemini Analysis

-   Add optional Gemini-based analysis.
-   Improve understanding of unfamiliar client wording.
-   Verify proposed claims against original source evidence.
-   Reject unsupported claims.
-   Retain rule-based analysis as an offline fallback.

### 3. Approval Notifications

-   Send notifications when important client decisions change.
-   Notify relevant project reviewers about approvals.
-   Prevent duplicate notifications from repeated events.
-   Improve visibility into pending decisions.

### 4. Advanced Requirements Engineering

-   Improve semantic conflict detection.
-   Strengthen requirement traceability.
-   Support additional document formats.
-   Improve extraction from scanned documents and tables.
-   Introduce more advanced requirement quality checks.

### 5. Project Management Integrations

-   Connect with project management platforms.
-   Integrate issue tracking tools.
-   Support communication platform integrations.
-   Improve collaboration between clients, analysts, and developers.

### 6. Advanced Estimation and Analytics

-   Improve effort estimation using historical project data.
-   Support configurable cost models.
-   Provide better schedule and resource planning.
-   Analyse recurring scope changes and project risks.

------------------------------------------------------------------------

## Expected Impact

  -----------------------------------------------------------------------
  Stakeholder                         Expected Benefit
  ----------------------------------- -----------------------------------
  Clients                             Clearer requirements and a
                                      structured way to answer questions.

  Freelancers                         Better understanding of client
                                      expectations and scope.

  Project Managers                    Improved visibility into decisions
                                      and changes.

  Business Analysts                   Easier identification of ambiguity
                                      and contradictions.

  Developers                          More traceable and reviewable
                                      requirements.

  Software Agencies                   Better project documentation and
                                      scope management.
  -----------------------------------------------------------------------

### Overall Impact

-   Reduce misunderstandings.
-   Improve requirement clarity.
-   Preserve source evidence.
-   Make client decisions traceable.
-   Identify potential scope creep earlier.
-   Improve project estimation discussions.
-   Support more reliable project handoffs.

## Contributing

ClarityFlow is a student hackathon project. Contributions, suggestions,
and feedback are welcome.

To contribute:

1.  Fork the repository.
2.  Create a branch for your changes.
3.  Implement and test your improvements.
4.  Submit a pull request describing the changes.

Please ensure that new functionality does not silently convert
assumptions into confirmed requirements or unresolved conflicts into
approved decisions.

## Team

**Project Name:** ClarityFlow

**Team Name:** Team Liminal

**Team Leader:** Moniss Vijayabaskaran

**Team Members:** - Gokul Sudhakar - Harshith Reddy Bathula - Tharun
Kumar Kode

**GitHub Repository:**\
https://github.com/SVMoniss/ClarityFlow-TryHackingMe

## License

See the `LICENSE` file in the repository for the applicable licensing
terms.

## Project Vision

ClarityFlow is designed to be more than a requirement extraction tool.

It aims to support the complete journey from understanding client
expectations to identifying conflicting instructions, recording
decisions, maintaining approved scope, evaluating new requests, and
preparing reliable project handoffs.

**From unclear client communication to verified software delivery.**
