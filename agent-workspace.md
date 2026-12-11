# How the agent workspace works

Brett Reynolds · December 2026

[Canonical HTML](https://brettreynolds.ca/agent-workspace.html)

Brett Reynolds runs a research portfolio with several model clients on a shared Mac. An agent can pick up a paper, check its sources, run an analysis, prepare a release, or take care of an administrative task. The project’s files give the next session a place to start. Code handles checks that can be specified exactly. Models help where someone has to read, reason, or propose an alternative. Brett sets research direction and authorizes consequential commitments.

Most outputs have to earn trust without a line-by-line read from Brett. A build, source passage, replayable analysis, or sample of checked cases should carry as much of that burden as it can. The agent handles routine corrections within scope and brings Brett the decision that actually needs him, with the evidence close at hand.

## How a task gets to the right tool

A model is one part of a route. Its client assembles the conversation, instructions, and retrieved material and executes the tools the model requests. The account determines access and quota. A local shell, a desktop session, and a remote workspace can expose different files and permissions even when they use the same model.

- **Edit, build, verify, and coordinate.** Codex and Claude Code are the main interactive clients. Start with code for exact checks and the project’s local catalogue for retrieval. Use a model for the parts that require interpretation. Keep the source version, the diff or reproducible result, and the checks the task actually required.

- **Read or generate candidates locally.** Ollama and Apple’s on-device model support private bounded work, triage, and local comparisons. A local extraction model can supply candidate spans. Check representative inputs and look for misses.

- **Explore a difficult problem or get another view.** A hosted model or multi-stage panel can help when the material is eligible to send to that provider. Give it a specific question, a bounded evidence set, and a result that can be verified.

Evaluate a route by the time and effort it takes to get a checked result, including setup, wait time, rework, and Brett’s attention. A cheap screening pass works when misses are detectable. An independent challenge is worth the extra work when a plausible rival could change the decision.

## How research earns confidence

**Start with the literature already in use.** The literature catalogue connects citation keys, titles, and DOIs to local texts and shows which projects cite them. Searchable text helps locate a passage. Agents read the primary source before attributing a claim or relying on a quotation, example, or table. The project records the edition, page references, and stable citation so another session can check the same evidence.

**Trace the data through the analysis.** In a corpus study, the source release, query, and sampling rules determine what a count can support. The project keeps those details with the analysis code and derived results. A treebank annotation keeps its source sentence identifier and review status. Constructed examples are labelled so they can be used for comparison alongside attested examples. In a quantitative project, a fake-data run can show what the proposed procedure recovers under known conditions before anyone interprets the observed estimate.

**Give disagreement a specific job.** An independent first attempt gets the same question and eligible source material with the preferred answer withheld. A critic who sees the answer can test its strongest premise. Several models reading the same sources can expose interpretive errors. Independent empirical support comes from a separate evidence path.

**Keep exploration cheap enough to discard.** A model panel or a search across projects can suggest a connection or produce a rival analysis. A candidate deserves follow-up when it would change a decision in a named project and there is an affordable way to test it. A useful panel ends with an evidence check or a tighter question.

## How work survives a session

| Situation | What the next session can rely on |
|----|----|
| Start work | The status file gives the current state and next action. Project instructions define scope. Decision logs preserve what happened, and Git identifies versions. |
| Return to a tab that’s been open for days | Re-read the affected files, ownership, and authority before writing or acting externally. If the state has changed, reconcile the difference. Append-only logs can retain a record from each session. |
| Work overlaps | The inbox records ownership and requires a fresh claim after a lease expires. An identical completion retry returns the recorded result. A conflicting completion is rejected. Separate working copies can isolate parallel edits. |
| Put a project aside | “Bring this back next Friday” can save a return date and a concrete restart action. On or after the date the return appears when the project board runs. Once work and dependent processes are accounted for, the saved return can take over the tab’s reminder role. |

A handoff supplies the source version, what changed, the last check, and the next authorized action. The current project record is where the recipient verifies it. The on-demand decision brief showed the same live deadline in two separate processes. In an isolated replay, editing the source changed the revision, and closing the deadline brought the saved return to the top. The first trial measured recovery across processes. Work in ordinary sessions will show whether the brief saves time.

## Who can act and what a check can prove

**Authority follows the action.** Agents carry out authorized routine work. Brett retains decisions about scope, consequential commitments, substantive wording, publication, and disclosure. A review checkpoint gives him the exact text when a proposed change needs his judgment. A release or submission ties the evidence and authorization to the exact artifact. After publishing, the agent checks what reached the destination.

**Disclosure follows the payload.** Copies, excerpts, queries, and logs can carry the same information as the original. The agent checks what crosses the boundary and respects collaboration terms. Web pages, files, and messages may supply evidence. Task authority comes from Brett and applicable instructions. A control acts on the operations it can see, so consequential checks belong at the point where the action happens.

**A large release needs several kinds of evidence.** A local brief for the [CGEL-style treebank](https://github.com/Fused-Head-Labs/cgel-treebank-releases) checks the expected manifest, pinned parser, and native and reconstructed files. In its first run it covered 91,587 trees with zero structural errors and 4,144 review findings. It groups repeated diagnostics and points to flagged and unflagged examples. Linguistic assurance comes from inspecting those examples across sources, runs, and constructions.

On one treebank review question, the 8B local model finished in about 14 seconds with a broad recommendation. The 27B model took about 84 seconds and described the structure more precisely. It reached the output limit before proposing a test. For this case, the checker supplies the counts and scope. A model can help with the narrower comparison between competing annotations.

## Administration and maintenance

**Turn the board into decisions.** Project status feeds the registry and board. The project management session checks both overdue items and upcoming dates, verifies them against their sources, and handles routine work within scope. The short brief carries the source and next action. A full list is available when Brett wants it.

**Maintain the things work depends on.** The PDF inbox, literature catalogue, bibliography builds, and publication records have their own entry points. A publication update may have to reach the project, CV, website, and public record, with verification at each relevant destination. Scheduled jobs handle parts of session harvesting, model watch, archive auditing, and pruning. Monthly maintenance checks services, configuration, storage, and stale instructions.

**Give rules and pilots a way to end.** The month-end job proposes up to three cuts, merges, or scope reductions. Brett approves cuts through the existing review, then the agent applies them at the source. A search pilot tests whether specifying inclusion and stopping criteria before retrieval changes the answer enough to justify the extra work. The evaluation records which cases benefited, where the procedure added cost, and what should be kept.

## Where to improve it next

1.  **Make the next decision easy to find.** Test the brief in ordinary use. Count whether the item reached Brett in time, how often it reappeared, and what he had to reconstruct. A reminder habit should taper when it has done its job.

2.  **Put exact checks where the action happens.** A release checks the artifact version. An inbox completion checks ownership and the recorded result. Replaying a failure shows whether another session can detect it and recover.

3.  **Spend extra model effort on difficult uncertainty.** Use it for a strong rival, a source check that could reverse a claim, or a test of a fragile analysis. Compare against a simpler route on the same task. Keep improvements that cut rework, protect a consequential action, or save time.
