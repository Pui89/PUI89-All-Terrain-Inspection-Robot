# Sentinel Customer Discovery & Site Assessment Playbook v1.0

**Status:** SPECIFIED — not yet executed  
**Applies to:** PUI89 Sentinel, a human-supervised four-legged all-terrain inspection robot concept  
**Purpose:** Identify one bounded, commercially meaningful inspection problem and establish the real operating conditions before freezing product requirements.

## 1. Evidence rules

Every finding must be labelled as one of:
- **OBSERVED:** directly witnessed or measured by the PUI89 team.
- **REPORTED:** stated by an interview participant or site representative.
- **INFERRED:** interpretation or hypothesis derived from evidence.

Record source, date, participant role (not unnecessary personal identity), site context, permission status and confidence. Do not convert an inference into a customer fact. Keep contradictory evidence visible.

This playbook does not claim customer discovery, site access, customer validation, product-market fit, willingness to pay or a sale. Those remain **NOT YET VERIFIED** until supported by records.

## 2. Customer and use-case hypotheses

Treat these as hypotheses to investigate, not confirmed markets:
- Industrial facilities with repetitive inspection routes.
- Utilities or infrastructure operators with areas that are difficult or costly for staff to inspect.
- Warehouses and logistics facilities where routine visual inspection may be useful.
- Facilities requiring timestamped visual evidence and repeatable inspection records.

Potential roles to interview:
- Economic buyer / budget owner.
- Inspection or maintenance manager.
- Frontline inspector / operator.
- Site safety or EHS representative.
- IT / OT / cybersecurity representative.
- Procurement, legal or facilities representative.

Do not assume one person represents all roles.

## 3. Interview method

1. Obtain permission and explain that this is exploratory research, not a sales commitment or safety certification.
2. Ask about the current workflow before describing Sentinel.
3. Request recent concrete examples, including failures, delays and workarounds.
4. Quantify frequency, time, cost and operational impact only when the participant can substantiate them.
5. Ask what evidence an inspection report must contain and who uses it.
6. Explore site, safety, privacy, cybersecurity and procurement constraints.
7. Only after understanding the problem, describe the proposed four-legged inspection concept and ask for concerns.
8. Record verbatim notes only with permission. Do not record audio/video or collect personal or confidential information without explicit authorization.
9. Offer the participant a chance to correct the factual summary.

### Non-leading interview questions

- Please walk me through the last routine inspection of this area.
- What triggers an inspection, and how often does it happen?
- Which steps take the most time or create the greatest difficulty?
- Which areas are hard to access, and why?
- What happens when an inspection is delayed or incomplete?
- How do you currently document findings and prove that a route was inspected?
- Which conditions stop or change the inspection (people, vehicles, floor, weather, lighting, dust, moisture, communications)?
- What must a new tool never do?
- Who approves a trial, and what evidence would they require?
- What would make the proposed approach unsuitable?
- Is there an existing budget or procurement route for solving this problem? What evidence supports that?
- What would a successful, limited pilot need to demonstrate?

Avoid asking “Would you buy this robot?” as the primary evidence of demand. Stated enthusiasm is not a purchase commitment.

## 4. Site assessment procedure

Site assessment requires written site-owner permission and an authorized escort where required. No autonomous robot operation is implied by a site visit.

Capture:
- Site type, intended inspection task, route boundaries and restricted zones.
- Route length and checkpoints; passage width, headroom, doorways and turning space.
- Floor materials, transitions, thresholds, loose material, wet areas, ramps, stairs, gaps and edge hazards.
- Slope and surface conditions as measured or explicitly marked unknown.
- Pedestrians, forklifts, moving machinery, doors and other dynamic obstacles.
- Lighting variation, glare, shadows, dust, moisture, temperature and weather exposure.
- GNSS availability, wireless coverage, network restrictions and permitted offline operation.
- Required sensors, inspection targets, image quality and evidence retention rules.
- Privacy zones, signage, camera restrictions, data ownership and deletion requirements.
- Operator location, line-of-sight needs, emergency stop, safe stop location and retrieval procedure.
- Charging location, maintenance access, cleaning, storage and transport.
- Site induction, permits, insurance, cybersecurity and safety approval requirements.

Do not enter restricted areas, cross barriers, approach hazardous processes or collect images/data unless specifically authorized.

## 5. Initial no-go / defer conditions

Stop the assessment or mark the environment out of scope if:
- Site access or data collection permission is absent or unclear.
- A site safety representative has not approved the proposed activity.
- The route includes stairs, unprotected edges, hazardous atmospheres, explosive areas, high-voltage exposure, or other hazards for which Sentinel has no verified suitability.
- Safe human supervision, emergency stop, communications-loss response or retrieval cannot be established.
- Privacy, cybersecurity or data-handling requirements cannot be met.
- The proposed task requires the robot to make safety-critical decisions or replace a legally required human inspection.
- Site conditions exceed the currently documented and verified operating envelope.

A no-go finding is useful evidence. Do not weaken it to preserve a sales opportunity.

## 6. Evidence quality and decision record

For each finding, record:
- Finding ID and date.
- OBSERVED / REPORTED / INFERRED label.
- Source role and site context.
- Evidence summary and source artifact reference (if authorized).
- Permission and confidentiality restrictions.
- Confidence: high / medium / low, with a short reason.
- Contradictions, unknowns and follow-up needed.

Do not invent weighted scores, sample-size thresholds or market-size claims. Establish decision thresholds after the first discovery cycle and document why they are appropriate.

## 7. Required outputs

The discovery cycle should produce:
1. Ranked problem statements with evidence and unresolved contradictions.
2. A stakeholder and buying-process map.
3. A site constraint register and preliminary ODD boundary.
4. A list of must-have, should-have and out-of-scope requirements.
5. A bounded first mission candidate and measurable acceptance criteria.
6. An updated risk register and data permission plan.
7. A recommendation: proceed to requirements freeze, revise the use case, or stop.

Customer validation is not achieved by completing this document. It requires relevant stakeholder evidence, authorized site observations where appropriate, and documented acceptance of a defined pilot by the responsible customer representatives.

## 8. PUI89 operating constraints

- No paid APIs, subscriptions, cloud GPU use, purchases or procurement without explicit approval.
- No China-origin/control models, datasets, tools, cloud services, hardware or suppliers.
- No dataset, image, video, model or software resource is approved until commercial-use rights and provenance are verified from authoritative sources.
- No collection, upload or publication of customer/site data without written authorization and a documented handling plan.
- No fabrication, physical actuation, autonomous site test, deployment or sale claim from this playbook.
- Sentinel remains a four-legged inspection robot dog; this work does not change its physical architecture or intended use.

## 9. Current status

| Work item | Status |
|---|---|
| Playbook and interview protocol | SPECIFIED |
| Interviews conducted | NOT YET VERIFIED |
| Site visits conducted | NOT YET VERIFIED |
| Customer problem ranked from evidence | NOT YET VERIFIED |
| ODD accepted by customer/site | NOT YET VERIFIED |
| Pilot acceptance | NOT YET VERIFIED |
| Product-market fit / willingness to pay | NOT YET VERIFIED |

**Next gate:** Complete authorized discovery and site assessment; then update Sentinel requirements and ODD from evidence rather than assumptions.
