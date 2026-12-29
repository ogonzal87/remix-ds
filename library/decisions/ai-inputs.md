# What should surround the prompt box?

These notes paraphrase Emily Campbell’s [Shape of AI](https://www.shapeof.ai/), a pattern library for AI interfaces, read in December 2026. It is one designer’s judgment, illustrated with products as they looked around 2025. We did not check those products. Count every note here as one source.

## Put a starting point beside the empty prompt

**Source summary** Campbell argues that an empty prompt box looks simple and still leaves many people stuck, because few know how to describe what they want. The site recommends a short list of relevant suggestions, examples people can reuse and templates with blanks to fill. Suggestions should follow what is on the page. Offering to summarize an empty document is the site’s example of a bad one. [Emily Campbell · Initial CTA](https://www.shapeof.ai/patterns/cta) [Emily Campbell · Open input](https://www.shapeof.ai/patterns/open-input) [Emily Campbell · Suggestions](https://www.shapeof.ai/patterns/suggestions) [Emily Campbell · Nudges](https://www.shapeof.ai/patterns/nudges) [Emily Campbell · Madlibs](https://www.shapeof.ai/patterns/madlibs)

**Remix’s take** Pick the starting point by how well people know the task. A repeated job with known inputs is a form, and calling it a prompt adds work. An open question needs examples. An experienced user may want the empty box.

**Try** one repeated task with a blank prompt, a prompt with three suggestions and a short form. Give it to a new person and to someone who does it daily. If the form wins for both, the task did not need a chat box.

## Show the rewritten prompt before it runs

**Source summary** Campbell wants automatic prompt improvement made visible. The person sees the new wording, can edit it and can still reach the original. The rewrite should preserve their constraints and flag anything it adds. Showing the prompt behind a finished example also helps others learn from it and reuse it. [Emily Campbell · Prompt enhancer](https://www.shapeof.ai/patterns/prompt-enhancer) [Emily Campbell · Prompt details](https://www.shapeof.ai/patterns/prompt-details) [Emily Campbell · Describe](https://www.shapeof.ai/patterns/describe)

**Remix’s take** A hidden rewrite makes a wrong result impossible to diagnose. People blame their own words for something the product added.

**Try** a rewrite that quietly adds one wrong assumption, such as a formal tone. Compare showing the full new prompt with highlighting only the additions. Long rewrites may be skipped, in which case the highlighted version should catch more.

## Treat a mode as a promise about behavior

**Source summary** Campbell describes a mode as a contract. Entering and leaving should be deliberate, the active mode should stay visible and the available tools should change with it. The product should decide what carries over, such as attachments or memory. The active model, voice or filter should also be visible, along with which one applies when a personal and a team setting conflict. [Emily Campbell · Modes](https://www.shapeof.ai/patterns/modes) [Emily Campbell · Model management](https://www.shapeof.ai/patterns/model-management) [Emily Campbell · Voice and tone](https://www.shapeof.ai/patterns/voice-and-tone) [Emily Campbell · Filters](https://www.shapeof.ai/patterns/filters)

**Remix’s take** If switching a mode changes only the output, it is a setting and belongs with the other settings. A mode earns its own control when the same button would do something different. Model names tell most people nothing, so describe the trade in speed, cost or quality.

**Try** switching from a planning mode to one that makes changes, halfway through a task. Ask people what the send button will do now and what happened to their attached file. Wrong answers mean the mode is too quiet or should not exist.

## Give each attachment a job

**Source summary** Campbell notes that an attached file might be the subject, a style to imitate or one source among several. The interface should let people say which. Sources a person added should be distinguishable from ones the AI found, and people should be able to remove a source after seeing the result. [Emily Campbell · Attachments](https://www.shapeof.ai/patterns/attachments) [Emily Campbell · References](https://www.shapeof.ai/patterns/references)

**Remix’s take** A file chip usually shows a name and a close button. The missing part is the role. Without it, the AI may copy the wording of a document someone attached only for its layout.

**Try** attaching last year’s report to a request for this year’s. Compare a plain chip with one that says “Use for facts” or “Use for style.” Look for last year’s numbers in the output. If the AI infers the role correctly nearly every time, show its guess and skip the question.

## Keep style changes apart from meaning changes

**Source summary** Campbell separates actions that change how content sounds or looks from actions that change its structure. A style change should leave claims and order alone. Changes to structure should show what moved or disappeared. Graded settings can work better than a vague command such as making text more technical. [Emily Campbell · Restyle](https://www.shapeof.ai/patterns/restyle) [Emily Campbell · Restructure](https://www.shapeof.ai/patterns/restructure) [Emily Campbell · Parameters](https://www.shapeof.ai/patterns/parameters)

**Remix’s take** “Make it friendlier” sounds harmless, so people review it less. That makes it the wrong place for a deadline to go missing. Group these actions by what they are allowed to change.

**Try** running a tone change on a message with a date, a price and a refusal. Check whether all three survive. If they often do not, a menu label cannot keep the promise and the result needs a visible comparison.
