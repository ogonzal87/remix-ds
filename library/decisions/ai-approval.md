# When should AI stop and ask?

These notes paraphrase Emily Campbell’s [Shape of AI](https://www.shapeof.ai/), a pattern library for AI interfaces, read in December 2026. It is one designer’s judgment, illustrated with products as they looked around 2025. We did not check those products. Count every note here as one source.

## Ask for approval only when a mistake is hard to undo

**Use when:** an AI agent can act for someone, such as search, send, delete or pay.

**Do:** let it search and draft freely. Make it wait before it spends money, shares data or overwrites work. If someone turns approvals off, keep a clear warning on screen.

**Why:** if it asks about everything, people approve without reading.

**Example:** an agent called Cofounder shows a red alert while approvals are off.

**Source:** Shape of AI, one designer’s pattern library. We didn’t check the products it shows. [Emily Campbell · Verification](https://www.shapeof.ai/patterns/verification), [Action plan](https://www.shapeof.ai/patterns/action-plan)

## Try AI on three rows before running it on all of them

**Use when:** AI will fill or change many records at once.

**Do:** run it on a few rows first. Show the new values beside the old ones, and the cost of the full run. Pick unusual rows, such as an empty one and a very long one.

**Why:** it is easier to judge a real result than a description. Easy rows can hide the problem.

**Skip if:** the person has run the same prompt before and trusts it.

**Example:** imagine cleaning up 400 addresses. Three test rows show that the AI drops apartment numbers before it does that 400 times.

**Source:** Shape of AI, one designer’s pattern library. We didn’t check the products it shows. [Emily Campbell · Sample response](https://www.shapeof.ai/patterns/sample-response), [Auto-fill](https://www.shapeof.ai/patterns/auto-fill)

## Say whether “Try again” replaces the old version

**Use when:** people can ask AI to redo a result.

**Do:** use two clear buttons, such as “Replace” and “Keep both”. Keep older versions easy to find. Show edits to part of a document as suggestions until someone accepts them.

**Why:** “Try again” doesn’t say what happens to the version on screen. People find out after they lose it.

**Skip if:** keeping every version makes the right one hard to find. Then limit the history and let people pin one.

**Example:** imagine someone who liked the second paragraph of the old draft. With “Replace” they know to copy it first.

**Source:** Shape of AI, one designer’s pattern library. We didn’t check the products it shows. [Emily Campbell · Regenerate](https://www.shapeof.ai/patterns/regenerate), [Inline action](https://www.shapeof.ai/patterns/inline-action), [Variations](https://www.shapeof.ai/patterns/variations), [Branches](https://www.shapeof.ai/patterns/branches)

## Let people pause a long AI task, not only stop it

**Use when:** an AI task takes minutes or has several steps.

**Do:** offer pause as well as stop, and say what stopping would lose. Give each step a name, such as queued, running, waiting for you or failed.

**Why:** a spinner looks the same when the AI is working and when it is waiting for you.

**Skip if:** the task ends in a few seconds.

**Example:** imagine a five-step task that fails at step three while you are in another tab. When you return, you should see what finished and what didn’t.

**Source:** Shape of AI, one designer’s pattern library. We didn’t check the products it shows. [Emily Campbell · Controls](https://www.shapeof.ai/patterns/controls), [Stream of thought](https://www.shapeof.ai/patterns/stream-of-thought)

## Show the price next to the Generate button

**Use when:** AI results cost credits or money, or come in draft and final quality.

**Do:** put the cost on or beside the button, in a form people can compare, such as “12 of your 100 credits”. If it makes a draft, say what is lower, such as the resolution. Keep the settings for the final version.

**Why:** people can decide before they spend. A rough result without a label looks like a bad product.

**Example:** imagine “12 credits” on a button. It means little until people know they have 100 a month.

**Source:** Shape of AI, one designer’s pattern library. We didn’t check the products it shows. [Emily Campbell · Draft mode](https://www.shapeof.ai/patterns/draft-mode), [Cost estimates](https://www.shapeof.ai/patterns/cost-estimates)
