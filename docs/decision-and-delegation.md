# Decisions, delegation, and obligations

This guide translates the 9 December 2026 project discussion into a contributor procedure. It applies to task definition, review, and the design of consequential agent work. The templates record decisions and evidence. They do not implement an executor, permission gateway, regulator, or appeals service.

The working test is practical: what can the person with least power refuse, challenge, or get corrected while there is still time? A completed process can leave someone with an unmet need. Keep that need and its owner visible.

## Keep ordinary contributions lightweight

For an offline tool, experiment, or documentation change, record the task, scope, acceptance example, verification command, and maintainer who can decide acceptance. Use the additional fields only when external effects or consequential permissions make them relevant.

An existing instruction can already authorize the required work. Record that grant; repeated confirmation adds no authority. A general invitation to contribute does not authorize unrelated publication, spending, access to private data, or changes to another service.

Start with the [build brief](../.github/ISSUE_TEMPLATE/build.md) and finish with the [pull request record](../.github/pull_request_template.md).

## Who decides, and how a task reaches a decision

### 1. Establish the goal and grant

The task sponsor identifies the problem, intended beneficiaries, proposed deliverable, and acceptance criteria. The relevant owner authorizes the actual tools, data, environments, and actions. A repository maintainer can authorize repository work within their powers; duties imposed on people outside the repository need authority from the appropriate institution.

Record any material effects on people who did not initiate the task. They need a usable way to submit evidence and challenge the framing. Give reasons when a material alternative or affected group is excluded. An acceptance target remains open to challenge even when it can be measured accurately.

### 2. Assess the evidence

The builder supplies reproducible evidence. A reviewer checks the relevant version, attempts an input or challenge the builder did not supply where useful, and records the limits of the result. For consequential uses, provide qualified assessment with conflicts disclosed and enough access to examine the underlying evidence.

Separate three judgments:

| Judgment | Responsible role |
| --- | --- |
| What happened, and what do the tests or observations support? | Evidence reviewer, with relevant expertise and visible disagreement. |
| What objective, burden, and scope are authorized? | Task sponsor and the owner or public institution entitled to make that choice. |
| Does the action respect affected people's rights and consent, and what remedy is available? | The designated rights/consent reviewer or applicable external institution. |

For a small offline contribution, roles may be held by the same person if disclosed. A consequential operator cannot demonstrate independence by relabeling its own review. A source, a model score, or a successful test does not supply missing authority.

### 3. Make and record the decision

The named maintainer decides whether repository work is accepted, needs revision, or is held, taking the review into account. Record reasons for resolving material disagreements and for rejecting relevant alternatives. Merging a PR does not grant deployment permissions or legal authority over affected people.

When work concerns public duties, the design must name the public body that adopts the general rule, the official who applies it, and the independent route for rights review. Those are proposed institutional roles until an actual jurisdiction grants them. This repository does not stand in for a legislature or court.

### 4. Provide review and a stopping point

Name the person or body that can review the task decision, the response deadline, and the last reviewer for that decision. The authorized decision operates unless stayed or revised through that route. Material new evidence, changed conditions, or a relevant rights violation can justify reopening it. Repeating the same disagreement does not create an unlimited sequence of reviews.

For consequential services, define how a person can obtain correction or interim help before the material consequence occurs. Specify who can provide it and the resources required. A complaint process whose deadline is later than the threatened harm leaves the timing problem unresolved.

Emergency powers require an existing, limited grant, an accountable decision maker, prompt review, and an expiry or renewal condition. Describing a situation as urgent does not create those powers. A builder can stop their own work and report a concern within the authority already held.

### 5. Preserve what is still owed

Closure of a task or review does not automatically close its obligations. Record remaining unmet needs, harms, uncertainties, and follow-up, each with an owner and next action. Use `outcome unknown` when an external effect has not been confirmed.

For example, a hypothetical fair allocation of 50 homes among 80 households could settle that allocation while leaving 30 households needing assistance. The review should preserve available interim assistance, the responsible institution, the next capacity decision, and the unresolved need. Procedural fairness does not manufacture the missing homes.

## Assess a risk claim before choosing a restriction

Anyone may report a concern in ordinary language. The responsible investigator develops the assessment; the person exposed to harm should not have to prove the complete causal mechanism before receiving attention.

A proposed restriction needs a record of the specific harm, exposed people, causal steps, supporting observations or established mechanisms, extrapolations, assumptions, and contrary evidence. Include the opportunity to detect and interrupt the sequence, the burdens of delay or inaction, and the restriction's expected effect and costs. Identify the unresolved proposition most likely to change the decision and the evidence that could resolve it.

| Finding | Proposed response to be authorized by the appropriate owner |
| --- | --- |
| A concern identifies an unresolved possibility with little support. | Investigate that uncertainty and preserve relevant evidence; a broad restriction needs further justification. |
| A supported pathway to serious harm lacks an essential control. | Limit the relevant exposure or use a temporary hold with a specified review/release condition. |
| A critical control demonstrably fails. | Suspend the affected permission, activate the appropriate fallback, preserve records, and review before restoration. |
| Capabilities, permissions, operating conditions, or important evidence materially change. | Reassess before expanding exposure. |

The evidence reviewer assesses support and uncertainty. The authorized owner decides the action under the applicable standard and records the reasoning. A separate appeal or oversight route examines the exercise of that power. Preserve technical disagreement; do not turn the word `plausible` into either an automatic veto or an automatic dismissal.

The operator must justify the proposed activity's conformity with its authorization. The authority imposing a restriction must justify its scope, likely effect, duration, and conditions for release. Protective institutions remain subject to challenge and withdrawal of excessive powers.

## Design consequential AI authority as a limited grant

Before operating a system with effects on someone's access, records, money, or essential services, identify the actual owner and authorizer. The grant needs the system/version, context, affected population, task, allowed data and actions, excluded actions, evidence requirements, and expiry or review date. State which decisions remain with accountable people.

Permissions should be enforced outside the model where feasible, through mechanisms such as scoped credentials and a separate service that checks allowed actions. An instruction to remain in bounds is not evidence that the boundary exists. Verify both blocked operations and the consequences of permitted operations.

Grant authority in stages with separate evidence for each expansion:

1. Evaluation without effects on people's entitlements.
2. Observation alongside the current process, without decision authority.
3. Specified assistance under monitored conditions.
4. Additional permissions only after a separately authorized review.

For example, a housing-support assistant could summarize authorized records while having no credential to terminate support or change priority. An official considering a consequential recommendation would need underlying evidence, sufficient time, and actual power to reject it. Assess those conditions in practice; a human approval field does not prove meaningful review.

### Intervention and restoration

For every consequential permission, record a trigger, immediate response, responsible operator, service fallback, and restoration authority. The authorization should cover at least attempted actions outside scope, confirmed critical failures, material system changes, unavailable monitoring or fallback, and expiry.

An attempted excluded action should be blocked and recorded. A compromised control requires suspension of the affected permission and investigation. Stop or reduce only the relevant operation as the safe-transition plan requires; preserve continuity of necessary service. Name who can restore authority and what evidence they must examine.

A change in model, connected tools, data access, or action scope may require reassessment. Do not claim that rolling software back repairs every harm already caused. Individual relief, repair, and checks for similarly affected people remain separate obligations.

## What a verification result can establish

Keep these evidence levels distinct:

- **Authored example:** observed behavior on the supplied input and assumptions.
- **Independent check:** a separate operator or relevant challenge, with its actual scope and result recorded.
- **Operational evidence:** observations in the authorized environment, including failure and intervention behavior.
- **Affected-person outcome:** evidence about benefit, burden, correction in time, and needs that remain unmet.

Success at one level does not establish the next. Do not describe fixtures as field validation or promote a complete authorization record into proof that an action was justified. Report failures and unresolved disagreements alongside successes. A reviewer should be able to reproduce the technical result and see the limits of the claim.

NIST's voluntary [AI Risk Management Framework Core](https://airc.nist.gov/airmf-resources/airmf/5-sec-core/) includes assigned disengagement responsibility (MANAGE 2.4) and monitoring with appeal, override, incident response, and recovery (MANAGE 4.1). It offers relevant guidance; the forms here still require actual implementation and evidence of effectiveness in their intended setting.
