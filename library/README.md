# Design System Precedents

`remix-ds` and `remix-ds-distill` read the same index. The shared lookup builds it on demand from the **26 shared notes** in [decisions](decisions/). Personal mode adds private digests from a separate workspace. The index is built in memory for each lookup. A row ends in `shared` or `private`.

This library is small on purpose. It holds only decisions about design systems work, and it grows as new sources are distilled and published.

## Whose idea is it?

Each heading says what to do. **Use when** names the situation, **Do** and **Why** give the advice, and **Skip if** names an exception when there is one. **Example** is what a real person or product did, and **Source** links to it. The advice is Remix’s wording unless the example says the person recommended it. An example that starts with “Imagine” is invented. If you share a note, credit the source for what they did or said and Remix for the rest.

## Find a decision

Each decision carries one or two discipline tags. Start with the problem. Keep a connection only if it changes what you would try. Repeated accounts of one event count as one source. The 18 notes on AI interfaces all come from one pattern library, so they count once between them.

From the repository root, try the same lookup the skills use.

```sh
python3 -B core/library.py index --standard
python3 -B core/library.py show systems/write-the-real-content-before-choosing-cards-or-a-table --standard
```

| What are you deciding? | Notes |
| --- | --- |
| [What should a correction change?](decisions/revision.md) | Show a design change everywhere it will appear before approving it. |
| [Which decisions should a system make for us?](decisions/systems.md) | Make the most important choice easy to change in a generated page. Write rules for motion and contrast, not only for colors. If people keep overriding a setting, make it an option. Write the real content before choosing cards or a table. Agree on what a button does and let each platform build its own. Put the hard parts in the shared component. Build all prototypes in one shared copy of the product. |
| [When should AI stop and ask?](decisions/ai-approval.md) | Ask for approval only when a mistake is hard to undo. Try AI on three rows before running it on all of them. Say whether “Try again” replaces the old version. Let people pause a long AI task, not only stop it. Show the price next to the Generate button. |
| [How can people tell what the AI did?](decisions/ai-evidence.md) | Mark AI content until a person has checked it. Say what the AI button does instead of using a sparkle. Link each AI claim to the exact passage it came from. Tell people what to check instead of “AI can make mistakes”. Make the AI avatar show what it is doing before giving it a personality. |
| [What should surround the prompt box?](decisions/ai-inputs.md) | Put examples next to an empty prompt box. Show people how the AI rewrote their prompt. Use a mode only when the same button does something different. Ask what an attached file is for. Separate “change the tone” from “change the content”. |
| [What should AI remember, reach and share?](decisions/ai-data.md) | Tell people the moment the AI saves a memory. Treat emails and documents the AI reads as unsafe. Ask separately about recording, storing and AI training. |

The [digest format](schema/decision.md) describes how to add personal notes. The ID of a shared note comes from its filename and heading. If you change a heading, add the old and new ID to [renamed.json](decisions/renamed.json) so that older links still work. Private digests have explicit IDs. [Installation and scope](../README.md) explain how to select a library.

## Component guidance

The [Design Systems Library](design-systems/README.md) is a second source. It compares official guidance on buttons, menus, dialogs, toasts, switches and pager navigation across five design systems. The separate `ds` lookup reads it, and it is not counted among the notes above.

## Prototype mistakes

[What not to do when prototyping](prototype-mistakes.md) lists visual habits that make an interface look generated, with what to do instead. `remix-ds` reads it before styling a prototype. It comes from one article and is not counted among the notes above.

## Reuse the notes

The original notes are available under [CC BY 4.0](../LICENSES/CC-BY-4.0.txt). Follow the source links for the creators’ own accounts. See [attribution and exclusions](../NOTICE.md).
