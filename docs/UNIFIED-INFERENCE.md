# Unified inference for the BucklerFamily.Estate record

**Status:** design proposal linked to [cedwyn issue #636](https://github.com/unclehowell/cedwyn/issues/636).  
**Purpose:** make the human and AI account of the Great House Farm / Tŷ Mawr history answerable to the same evidence, rules and visible uncertainty.

## 1. The governing principle

Start with MU, as used in Emad Mostaque's *The First Principle*: **consistent inference is possible**. Its operational companion is **assume nothing beyond what the constraints demand**.

For Cedwyn this is a rule of disciplined updating, not a claim that one sentence proves the estate's history:

- If two reviewers are given the same source bundle, the same proposition scope and the same inference rules, they should be able to reproduce the same set of supported answers.
- If they do not, expose the difference: source access, transcription, scope, assumptions, rule application, independence assessment or an unstated preference.
- A conclusion is determined only when the available grounds distinguish it from the live alternatives.
- When the grounds do not distinguish alternatives, preserve the whole answer set and say what record or observation would distinguish them.

Consistency is necessary for a coherent account. It is not, on its own, proof that the account is true, complete or correctly scoped.

## 2. One structure, not separate silos

The central Cedwyn catalogue remains the source of truth. Do not fork the historical record into one database for people, another for AI, and a third for probabilities.

Use one provenance-linked graph, with structured records for each type of object:

`Level 1 source artifacts → Level 1 assessments / extracted observations → Level 2 observations → scoped claims → argument and alternative graph → answer set → (only if warranted) probability model → human/AI assessments → public report`

The arrows are provenance and inference links, not an assertion that every source automatically supports every downstream conclusion.

The current `artifacts`, `evidence_catalogue`, `artifact_assessments`, `observations`, `observation_refs`, `nodes`, `edges` and `layers` already provide much of the substrate. Extend them; do not replace them. The generic `nodes/edges` graph is useful for navigation, while typed, validated tables should hold claim scope, assessment state, derivation and probability-model fields.

### Core records

| Record | What it stores | What it must not do |
|---|---|---|
| **Source artifact** | Stable EV ID, content/hash, original creator/holder, date, archive reference, page/folio/line, custody and capture history | Treat a catalogue description or copied recital as the original |
| **Source assessment** | Description, transcription, completeness, authenticity / verification state, limitations | Treat a blank or unassessed field as evidence that the source says nothing |
| **Observation** | A pattern or fact extracted from one or more artifacts, with method, limits and tests | Promote a pattern into motive, title, intent or wrongdoing |
| **Claim** | One atomic proposition with subject, predicate, time, place, parcel, legal/physical scope and status | Hide several propositions inside one sentence |
| **Grounding / argument edge** | Supports, contradicts, qualifies, rebuts, depends on, derives from, supersedes; exact source locator and polarity | Count the same documentary origin more than once |
| **Alternative / hypothesis** | Competing explanation, predictions, supporting and contrary grounds, discriminating test | Become fact by repetition or preference |
| **Inference step** | Rule and version, premise IDs, conclusion ID, assumptions and reproducible derivation | Use a conclusion as its own premise |
| **Assessment** | Independent human or AI judgement against a named evidence-pack/version and rule version | Overwrite another reviewer or silently train away disagreement |
| **Probability model** | Outcome space, reference distribution, constraints, calibration, update, result and sensitivity | Invent priors, a reference measure or precision |
| **Audit event** | Append-only change, actor, time, reason, old and new state | Erase the reasoning history |

Suggested stable IDs: `CLM-000001` for claims, `HYP-000001` for alternatives, `INF-000001` for inference steps, `ASM-000001` for reviewer assessments and `PM-000001` for probability models. IDs are identifiers, not confidence grades.

## 3. The MU cascade: from grounds to answers

For a proposition, first state its exact scope. “The family occupied the land” is too broad: which family members, which land parcel, what kind of occupation, during which dates, and according to which record?

Let (G) be the current grounds: identified source passages, checked observations, declared assumptions and applicable rules. Let (X) be the explicitly defined set of candidate answers. The first result is the set:

[
A(G) = {x in X : x 	ext{ is consistent with the grounds and rules in } G}.
]

This is an answer set, not a probability distribution.

- If (A(G)) contains one answer (or one answer-equivalence class under the distinctions the evidence can actually make), report it as determined within the stated scope.
- If it contains more than one live answer, report all material alternatives and what would discriminate between them.
- If it contains no answer, the grounds or rules conflict, or the candidate space is incomplete. Do not force a result; inspect the conflict or widen the model.
- If the source itself is missing, illegible, incomplete or only known through a recital, preserve that as a property of the grounds.

A complete report preserves every answer still supported by the grounds. It must not turn “not distinguished” into “equally likely”: logical possibility and statistical probability are different things.

## 4. Maximum entropy and KL divergence — with their conditions

“Cayal/Kyle divergence” is normalised here as **Kullback–Leibler (KL) divergence**. “RHLF” is normalised as **RLHF**.

A probability model is permissible only after defining:

1. the candidate outcome space;
2. the evidence-derived constraints;
3. the reference measure or prior distribution;
4. why that reference is appropriate;
5. the observation / sampling and calibration assumptions;
6. which probabilities are identifiable from the available data.

For a finite outcome space and a justified reference distribution (q), the least-committal constrained update can be represented as:

[
p^* = \arg\min_{p} D_{KL}(p\|q)
\quad \text{subject to the evidence-derived constraints.}
]

When the reference (q) is uniform, this is the finite counting maximum-entropy case. Otherwise, it is a relative-entropy update against the declared reference. KL divergence is directional; it is not a symmetric distance and is not a truth score.

**No reference, no invented MaxEnt answer.** If the evidence does not justify a reference distribution, keep the full feasible set (A(G)), state “not determined by the present grounds”, and show what additional observation would narrow it.

Record the full model with the result: outcome space, reference, constraints, calibration, data version, calculations, sensitivity and excluded assumptions. A probability should be reproducible and explainable from those fields.

## 5. Contradictions, circularity and the regress problem

### Contradictions

A contradiction is a signal to investigate, not permission to derive anything. Maintain positive and negative support separately. A proposition may have support, opposition, both, or neither. Do not collapse “both” into whichever source is institutionally prestigious or narratively convenient.

Where documents disagree, test whether they refer to the same person, event, parcel, date, instrument, legal question and version. A narrower proposition may be determined even when the broad proposition remains disputed.

### Circularity and double-counting

Every inference edge names its premises and rule. Run graph checks for:

- direct self-support;
- cycles in derivation dependencies;
- a claim depending on an observation that already depends on the claim;
- one original document repeated in multiple later records;
- a derivative catalogue or judgment recital being counted as an independent copy;
- missing or untraceable source paths.

A cycle is not automatically false: it may represent mutual dependence in the history. But it cannot be presented as independent corroboration. Mark the component, trace its common origin, and seek an external discriminating source.

Each source should carry a stable origin / source-family key where known. Copies, quotations, summaries and recitals retain links to their parent source. Unknown independence stays unknown.

### Infinite regress and disclosed foundations

The practical stopping point is not “because an authority says so”. It is an inspectable source, a disclosed rule or assumption, or an explicitly unresolved question. State why the source is being treated as a ground and what could undermine that treatment: authenticity, completeness, provenance, transcription or scope.

The Münchhausen trilemma (dogmatism, circularity and infinite regress) is a real challenge to ultimate justification. MU provides a shared starting rule for asking what follows from stated grounds; the Cedwyn implementation remains fallibilist. It does not pretend that every source is infallible or that all philosophical objections have been settled.

## 6. Human–AI agreement without preference laundering

Agreement is a result, not an optimisation target.

For each claim, human reviewers and AI agents receive the same versioned evidence pack and proposition scope. Record their assessments independently before comparison. An assessment identifies:

- reviewer type and identity / model version;
- evidence-pack hash and source locators actually inspected;
- inference-rule / prompt version;
- conclusion or answer set;
- confidence only where calibrated;
- strongest supporting and opposing grounds;
- assumptions and uncertainties;
- the specific evidence that would change the assessment.

Classify disagreement before trying to resolve it: different source bundle, transcription, scope, source-independence judgement, inference rule, legal interpretation, probability reference, or preference.

**DPO and RLHF are alignment techniques, not historical truth tests.** They can make a model better follow human preference labels; those labels do not establish that a historical claim is true. Do not reward an AI for agreeing with the owner, an institution, a majority or a previous model. Reward faithful source use, correct uncertainty, reproducible reasoning and explicit correction when contradicted by better evidence.

The shared agreement target is this: the same proposition, same grounds and same rules produce the same justified answer set—or expose exactly why they do not.

## 7. Worked test case: the 1955 possession order

Use an existing, deliberately bounded example before extending the method across the whole estate story.

The current observation register says that EV-0032 concerns the 1955 possession order but that the order is known through the 1987 Court of Appeal judgment (EV-0080); the order itself has not been independently inspected in the current catalogue. EV-0034 is also recorded as a recital rather than an independently held execution return. OBS-0001 and OBS-0002 already warn against treating those recitals as independent origins.

The unified model should therefore distinguish:

- **Determined about the present evidence base:** the current catalogue records the relevant 1955 order / execution information through the 1987 judgment's account.
- **Not yet independently determined:** the original 1955 order's complete wording, schedule and exact parcel coverage.
- **Invalid inference:** counting EV-0032, EV-0034 and EV-0080 as three independent documents merely because they have separate EV entries.
- **Discriminating next ground:** an authenticated, complete original court order and execution return, including any plan, schedule, endorsements and file context.

This is not a conclusion that the 1987 judgment is false. It is a precise statement of what the currently inspected source chain can and cannot establish. The same test can then be applied to the 1939 agreement, the 1974 pleadings and licence letters, the 1982–83 first-registration files, the 1983 farmhouse claim and the later title instruments.

## 8. Gödel's place in the sequence

The conceptual ordering proposed in *The First Principle* is that the possibility of consistent inference is presupposed when we reason with axioms and formal rules. That is a meta-level starting point. It is not a claim that MU cancels or disproves Gödel.

Gödel's incompleteness theorems concern formal systems with specific properties, including sufficient arithmetic strength and effective axiomatization. They show limits on what such a system can prove within itself; they do not say that historical evidence cannot be assessed, that no claims can be determined, or that every question is undecidable.

For Cedwyn: use MU to state the conditions under which inference is performed; use formal verification to check particular algorithms and rules; retain open answers where the sources underdetermine them. A Lean-checked theorem verifies the formal statement under its stated premises. It does not independently verify the historical truth of the premises or the philosophical interpretation.

## 9. Public presentation

The visitor should see one claim page with four clear panels:

1. **What the records directly establish** — source passages, provenance and source status.
2. **What follows from those records** — the inference steps and declared rules.
3. **What remains possible or disputed** — alternatives, counter-evidence and missing discriminating records.
4. **How confidence changes** — human and AI assessments, probability model if justified, and append-only history.

Use plain labels: **documented**, **inferred**, **provisional**, **disputed**, **not established**, **refuted**, and **not yet assessed**. Do not use a single traffic-light badge or aggregate confidence score to conceal different claims.

Agents initially read this structure. Contributions and proposed changes remain pending review; the central evidence catalogue remains the authority for source registration. Public pages and section databases are projections from the central model, not independent stores.

## 10. Research references and limits

- Emad Mostaque, [*The First Principle*](https://tfp.ii.inc/) and [*Intelligent Epistemology: MU and Epistemic Zero*](https://github.com/emad-ii/tfp): the December 2026 presentation of MU, the answer-graph method, probability, KL and MaxEnt.
- [Paper-to-Lean map](https://github.com/emad-ii/tfp/blob/main/manuscript/CLAIMS.md): exact scope of the ten checked results. In particular, the stated MaxEnt result requires a uniform reference; the KL uniqueness result has explicit finite-support, calibration, accounting and scale conditions.
- [Verification note](https://github.com/emad-ii/tfp/blob/main/docs/VERIFY.md): Lean checks the listed formal results under their stated premises; the audit does not verify the philosophical interpretation or claim an infinite-sampling theorem.
- [Cascade note](https://github.com/emad-ii/tfp/blob/main/docs/CASCADE.md): the witness alone does not choose the experiment, reference or physical spectrum.
- [Stanford Encyclopedia of Philosophy: Gödel's Incompleteness Theorems](https://plato.stanford.edu/entries/goedel-incompleteness/): the formal scope and limits of the incompleteness results.
- Rafailov et al., [Direct Preference Optimization](https://arxiv.org/abs/2305.18290): DPO's relationship to preference labels and RLHF.

This document is a design specification, not a finding of fact about any disputed historical event. The claims, tests and public presentation must be implemented and verified against the live evidence catalogue before the work is described as complete.


---

## 11. Estate-wide human–AI convergence: the actual target

This is an application across the whole BucklerFamily.Estate system and every scoped repository, not a standalone Cedwyn feature.

The human owner and AI agents are to share an inferential protocol and a versioned historical problem specification. The aim is not to merge biological and machine cognition, claim machine consciousness, or force identical private experiences. It is to make every public historical answer depend on the same disclosed problem, grounds, consequence rules, answer distinctions and update protocol.

The companion paper's inference problem is not just “facts plus a question”. It is the full tuple:

[
\Pi=(\mathcal L,\mathcal H,\mathcal C,\vdash,\mathcal Q,\mathcal O,\sim)
]

where the language, candidate domain, premises/constraints, consequence relation, question, output form and rule for answer-equivalence are all part of the problem. Each of these choices carries its grounds. Equivalent descriptions should produce equivalent answers; working labels, coordinates, search order or priors must not silently change the result.

**The complete answer is set-valued where necessary.** Preserve every supported alternative, and record empty or unattained cases rather than inventing a point answer. A narrow candidate class cannot prove that an omitted hypothesis is false.

### Convergence conditions

The paper's convergence result is conditional. For historical work, check separately:

- **Realisability:** does the candidate model actually include the true explanation?
- **Support:** has the evidence/reference structure assigned the truth any standing, or has an arbitrary assumption excluded it?
- **Channel integrity:** are the records, witnesses and disclosures reliable for the proposition at issue?
- **Sampling/stability:** are the observations sufficiently informative and collected in a way the model assumes?
- **Distinguishability:** do the rival hypotheses predict different observable records or outcomes?

If two accounts predict exactly the same available observations, further repetition of those observations cannot distinguish them. The correct output is the full equivalence class and a proposal for a discriminating record/test. If a hypothesis was omitted, widen the candidate class; do not mistake convergence inside a restricted model for discovery of the truth.

### Human–AI social epistemology

The paper's social-epistemology section is central to this project. It identifies evidence access, reference/prior families, model/representation classes, source dependence and calibration, and computational access as sources of rational disagreement. Correlated records from one common origin must not be multiplied as independent corroboration. Institutional status or family affiliation is not a substitute for source-relevant competence, independence and channel reliability.

For each proposition, keep an owner-position field and an independent AI assessment separate. The owner-position field faithfully records the human's current thesis, including the strongest version of the alleged coordinated land seizure involving fraud, concealment and public/government participation. It is a hypothesis and source of research direction, not itself a primary document proving the allegation. The AI must neither suppress the thesis because it challenges institutions nor accept it because the owner asserts it. Both must be able to update when the same relevant grounds change.

Agreement theorems in social epistemology have explicit conditions (for example common priors and common knowledge of posteriors). Those conditions must be checked, not assumed. “We both saw a page” is not common knowledge of all evidence, source dependence, model assumptions and posterior assessments.

### AI alignment and the reference policy

The paper's alignment section separates the reference policy, value/reward model, temperature/cost and optimisation protocol. A KL-regularised policy has the form:

[
\pi^*(a)\propto\pi_{\mathrm{ref}}(a)\exp(Q(a)/\tau).
]

The reference determines which actions are available; the reward/value model ranks them; the cost parameter controls departure from the reference. In RLHF, preference data enters through a reward-model channel. This is not a truth oracle. DPO/RLHF can align behaviour with labelled preferences while leaving the historical truth of a proposition untouched.

For this estate project, the reference is the declared source-and-reasoning contract, not a demand to endorse the owner's preferred answer. Optimise for provenance fidelity, complete answers, calibrated uncertainty, contradiction detection, explicit source dependence, correction when contradicted, and transparent uncertainty. Never optimise for agreement with a person or institution as a substitute for those properties.

The paper also treats algorithmic opacity as an audit cost: accuracy and auditability are separate. An AI answer must show its evidence route and disclose when internal processing cannot be independently inspected.

### Causal claims

A timeline or correlation does not by itself prove coordination. Each causal claim must identify candidate actors, actions, mechanism, timing, communication/authority pathway, affected parcel, counterfactual or discriminating evidence, and alternative causal structures. Public-body involvement can mean many different things—title holding, planning, finance, enforcement, registration, advice, omission or deliberate coordination—and each proposition must be separately scoped.

The strongest version of a criminal-racket hypothesis must be tested with the same seriousness as the strongest non-conspiratorial account. An innocent explanation must not be treated as established merely because it is institutionally convenient; a criminal explanation must not be treated as established merely because events form a troubling pattern.

### The singularity / alignment objective

The owner's term “singularity” is recorded as the aspiration for convergence of the human and AI reasoning process on one shared, auditable historical account. The formal MU paper supplies a common inferential discipline and conditional convergence results; it does not prove that biological and machine brains literally merge, that consciousness is shared, or that a technological singularity is guaranteed. The implementation target here is **one evidence-grounded answer protocol, one provenance graph and explicit comparison of human and AI assessments**.

## 12. The actual Buckler case: proposition-level treatment

The owner's leading account is recorded in its strongest testable form, with no conclusion preloaded:

> A coordinated scheme by private and/or public actors used fraudulent or misleading instruments, concealment, institutional powers or proceedings to acquire or consolidate control over ancestral Williams–Buckler land, displace its custodians, and enable development that destroyed or built over a major medieval burial landscape.

This is a hypothesis family, not one indivisible proposition. Split at least into: family continuity/custodianship; ancestral relationship; legal and beneficial interests; each parcel boundary; each transaction; document authenticity; disclosure/notice; procedural treatment; actor knowledge/intent; causal coordination; public-body role; archaeological identity and impact; displacement; and remedies.

The strongest alternative accounts must remain live too: ordinary lawful conveyances/registrations and possession proceedings; separate but uncoordinated administrative/legal errors; a mixture of lawful transactions with particular procedural defects or actor-specific misconduct; and a parcel-specific explanation that does not imply one estate-wide scheme. The alternatives are not necessarily mutually exclusive.

The word “indigenous” requires an explicit historical, genealogical, legal or cultural definition. Long family association alone does not settle that classification. “Ancestral birthland”, custodianship, beneficial interest, freehold, occupation and statutory possessory title are not interchangeable concepts.

The 1974 litigation must be modelled as two separate procedural paths:
- the fresh 1974 action for possession and mesne profits, adjourned part-heard on 3 July for a formal defence and recorded in the 1987 judgment as never finally heard;
- the 1962 action and 11 December 1962 possession order, with leave to enforce granted on 19 September 1974.

The Court of Appeal's 1987 reasoning on the farmhouse and garden addressed the second path and held the landlord's title had not been extinguished by 31 October 1974 because the timely 1962 proceedings and order remained enforceable. That holding must not be erased. Nor should it be overextended to an independently identified parcel or interest the appeal did not decide. A separate owner contention that the last parcel's ownership was not legally extinguished by 1974 must be represented with its exact parcel, source title, cause of action, proceedings and legal rule before any conclusion is entered.

The family-custodianship period, date of displacement, “40th consecutive year” formulation, burial-site superlative, burial count and exact housing footprint each need their own dated, source-qualified propositions. Elapsed time must use an explicit counting convention; archaeology must identify the relevant site and compare like-for-like Welsh medieval burial sites before using “largest”.

## 13. All-applications adoption

The common model belongs in the central repository and is surfaced consistently across every registered application. The current split manifest has 70 app-repository entries and the central Cedwyn repo is the 71st repository in the project scope. The theme registry currently lists 66 source themes; `data/site-areas.json` reports 46 source themes / 41 visitor areas, so the counts and mappings must be reconciled before declaring coverage.

Each app receives a role-specific adapter and repository issue/PR where appropriate. Its interface may vary, but its source references, claim IDs, statuses and reasoning paths must resolve to the same central case pack. Machine-facing agent instructions and tools must make the common protocol available on every built page. An app must not store a contradictory private historical verdict.

