# Design System Precedents

`remix-ds` and `remix-ds-distill` read the same index. The shared lookup builds it on demand from the **26 shared notes** in [decisions](decisions/). Personal mode adds private digests from a separate workspace. The index is built in memory for each lookup. A row ends in `shared` or `private`.

This library is small on purpose. It holds only decisions about design systems work, and it grows as new sources are distilled and published.

## Whose idea is it?

Each heading names a lesson Remix draws from the material. **Source summary** paraphrases the linked account. **Remix’s take** explains how we think the decision might apply elsewhere. **Try** describes an experiment we propose. Its outcome is still an open question. If you share an example, credit the source for what they described and Remix for the proposed experiment.

## Find a decision

Each decision carries one or two discipline tags. Start with the problem. Keep a connection only if it changes what you would try. Repeated accounts of one event count as one source. The 18 notes on AI interfaces all come from one pattern library, so they count once between them.

From the repository root, try the same lookup the skills use.

```sh
python3 -B core/library.py index --standard
python3 -B core/library.py show systems/try-the-content-before-choosing-the-component --standard
```

| What are you deciding? | Notes |
| --- | --- |
| [What should a correction change?](decisions/revision.md) | Show how one decision travels. |
| [Which decisions should a system make for us?](decisions/systems.md) | Start with familiar parts and leave the distinctive decision open. Carry behavior through visual changes. Expose the exception people keep needing. Try the content before choosing the component. Share the behavior across platforms. Build the part others cannot finish themselves. Give prototypes one shared playground. |
| [When should AI stop and ask?](decisions/ai-approval.md) | Match the check to the cost of a mistake. Test one row before filling the column. Say whether another try replaces or adds. Give a long run more than a stop button. Label the draft and its price before the run. |
| [How can people tell what the AI did?](decisions/ai-evidence.md) | Mark AI work until a person takes it over. Name the action instead of adding a sparkle. Link each claim to the passage behind it. Replace the blanket warning with the thing to check. Let the avatar report state before character. |
| [What should surround the prompt box?](decisions/ai-inputs.md) | Put a starting point beside the empty prompt. Show the rewritten prompt before it runs. Treat a mode as a promise about behavior. Give each attachment a job. Keep style changes apart from meaning changes. |
| [What should AI remember, reach and share?](decisions/ai-data.md) | Show a memory when it is saved. Treat connected content as untrusted. Ask separately about recording, keeping and training. |

The [digest format](schema/decision.md) describes how to add personal notes. The shared Markdown sections keep their IDs, derived from filenames and headings. Preserve those IDs when editing. Private digests have explicit IDs. [Installation and scope](../README.md) explain how to select a library.

## Component guidance

The [Design Systems Library](design-systems/README.md) is a second source. It compares official guidance on buttons, menus, dialogs, toasts, switches and pager navigation across five design systems. The separate `ds` lookup reads it, and it is not counted among the notes above.

## Prototype mistakes

[What not to do when prototyping](prototype-mistakes.md) lists visual habits that make an interface look generated, with what to do instead. `remix-ds` reads it before styling a prototype. It comes from one article and is not counted among the notes above.

## Reuse the notes

The original summaries and experiments are available under [CC BY 4.0](../LICENSES/CC-BY-4.0.txt). Follow the source links for the creators’ own accounts. See [attribution and exclusions](../NOTICE.md).
