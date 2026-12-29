# When should AI stop and ask?

These notes paraphrase Emily Campbell’s [Shape of AI](https://www.shapeof.ai/), a pattern library for AI interfaces, read in December 2026. It is one designer’s judgment, illustrated with products as they looked around 2025. We did not check those products. Count every note here as one source.

## Match the check to the cost of a mistake

**Source summary** Campbell ties approval to possible harm, scope and how easily an action can be reversed. Searching or drafting can go ahead. Spending money, exposing data or overwriting work should wait by default. People may turn a check off, but the interface should keep saying that it is off. The site’s example is an agent called Cofounder, which shows a red alert while approvals are disabled. [Emily Campbell · Verification, when to require it](https://www.shapeof.ai/patterns/verification) [Emily Campbell · Action plan](https://www.shapeof.ai/patterns/action-plan)

**Remix’s take** A design system can own the levels of risk, so each team does not invent its own. The state people forget is “approvals are off.” It deserves a component of its own, because the person who turned them off last week may not be the one watching today.

**Try** sorting ten AI actions in your product by what it would take to undo each one. Give the irreversible group a blocking step and the rest a notice with Undo. If people approve the blocking step without reading it, the step is protecting nobody.

## Test one row before filling the column

**Source summary** For AI that fills many records at once, Campbell suggests running a few first, showing them beside the current values and stating the cost of the full run. The sample should be the default when a run could overwrite work or use a lot of credits. People repeating a prompt they trust should be able to skip it. [Emily Campbell · Sample response](https://www.shapeof.ai/patterns/sample-response) [Emily Campbell · Auto-fill](https://www.shapeof.ai/patterns/auto-fill)

**Remix’s take** One result is easier to judge than a description of what will happen to 400. The first rows can also be the easy ones, so a clean sample may hide the failure.

**Try** a bulk edit that previews three records chosen because they are unusual, such as an empty field, a very long value and a duplicate. Compare it with previewing the first three. Count how many bad runs each version stops.

## Say whether another try replaces or adds

**Source summary** Campbell separates a retry that overwrites the last result from one that creates another version, and asks products to say which will happen. Edits to part of a document should appear as suggestions until someone accepts them. Changes should be marked, and earlier results should stay easy to find. [Emily Campbell · Regenerate](https://www.shapeof.ai/patterns/regenerate) [Emily Campbell · Inline action](https://www.shapeof.ai/patterns/inline-action) [Emily Campbell · Variations](https://www.shapeof.ai/patterns/variations) [Emily Campbell · Branches](https://www.shapeof.ai/patterns/branches)

**Remix’s take** “Try again” is a risky label because it never says what happens to the version on screen. Someone who liked the second paragraph of the old draft finds out too late.

**Try** the same rewrite with two buttons, Replace and Keep both. Ask people to recover a sentence from two attempts ago. If keeping everything makes the right version harder to find, limit the history and let people pin one.

## Give a long run more than a stop button

**Source summary** Campbell distinguishes stopping, which can lose progress, from pausing, which keeps it. Longer tasks may also let people skip to the result or queue the next request while work continues. Each step should have a named state, such as queued, running, waiting for approval or failed. [Emily Campbell · Controls](https://www.shapeof.ai/patterns/controls) [Emily Campbell · Stream of thought, making steps into states](https://www.shapeof.ai/patterns/stream-of-thought)

**Remix’s take** A spinner has one state and an agent has at least six. Name those states in the system before drawing them, and “waiting for you” stops looking like “still working.”

**Try** a five-step task that fails on step three while someone is in another tab. When they return, can they tell what finished, what did not and what stopping would throw away? Run it again with a screen reader.

## Label the draft and its price before the run

**Source summary** Campbell supports quick, cheaper drafts as long as people know they are getting one. The label should say what is reduced, such as resolution, length or model. Costs belong beside the button that spends them, in a unit people recognize, with a range when the total is unknown. Settings should carry over from draft to final. [Emily Campbell · Draft mode](https://www.shapeof.ai/patterns/draft-mode) [Emily Campbell · Cost estimates](https://www.shapeof.ai/patterns/cost-estimates)

**Remix’s take** A rough result with no label looks like a bad product. A label turns it into a choice. The price only helps if someone can compare it with something.

**Try** a Generate button that shows “12 credits,” then one that shows “12 of your 100 credits this month.” Ask people whether they would run it five times. If neither changes what they do, the number is decoration.
