---
name: remix-ds
description: Use Remix Design Systems to challenge component guidance, find counterexamples in product code, and generate evidence-backed scenarios for a designer to try in Remix Rule Lab. Use when deciding whether a design system rule should stand, change or allow an exception.
---

# Remix Design Systems

Find a design decision worth making. Let the designer experience the consequences before treating a rule as settled.

## Find a tension

Read the team's guidance, component implementation and actual call sites. Use the named component if supplied. For an open test, exclude previously discussed examples and favor a component with a concrete decision, observable consequences and contrasting uses. Follow the action into its handler and look for alternate controls and recovery paths before calling a capability missing. Skip routine conformance issues. If nothing conflicts, test a credible change of circumstances that could expose the rule's limit.

Describe the person, their task and the expectation the rule protects. Identify the smallest test suggested by the product alone **before looking up precedents**. Record precise locations. Distinguish documented intent, behavior verified by running code, observations from static inspection and invented conditions. Never infer user harm from code alone.

## Make the library earn its place

Follow the [shared evidence guide](../../core/guide.md) for each brief. Establish the product-only idea first. Use [the lookup](../../core/library.py) in the same mode throughout. If this skill folder is a symlink, find its real path first and resolve the relative links from there. For public or shared-only work pass `--standard` on every command. In Personal mode consider connected working principles. Flag transferable lessons only at a natural pause.

For primary button hierarchy, switches, pager navigation, action menus, confirmation dialogs or toasts (including Undo), also consult the [Design Systems Library](../../library/design-systems/README.md). Run `python3 -B core/library.py ds button` from the checkout in the same mode, substituting `switch`, `pager`, `menu`, `dialog` or `toast` as needed. Follow the action across components when they share a consequence. Use a full ID like `toast.primer` to revisit one entry. If the lookup fails, read the relevant section directly.

Keep guidance, its limits and the proposed test separate. Attribute the official source and section, mark adjacent patterns as analogies, and explain the condition that changes the recommendation. A count of systems is no evidence of usability. Preserve the product-only comparison. For an offline lab, embed only the relevant shared entries from `ds --json` with source links and review dates. Keep client behavior in the private project. The newsletter experiment uses `#newsletter` where installed. Never assume a connected lab includes it.

For each scenario, explain what the product alone suggested, which question the library added, what the designer can try and what the sources do not decide. Include this in the experiment and make the relevant evidence reachable from the resulting draft. Identify analogies explicitly. If there is no added value, say so.

For each useful precedent, identify what changed in the experiment because of it. Borrow a question, interaction, comparison or failure condition. Drop decorative parallels. If nothing fits, continue from product evidence and say so. Keep original source, note author's interpretation and new hypothesis separate. Cite the note and locator, and label anything unverified.

## Challenge the rule

Compare current behavior with a credible alternative in the same task. Change a condition that could reverse the recommendation. Give the designer something to do and a consequence to notice. Include the strongest reason to keep the original. Separate a rule change from a component fix, a usage error or missing evidence. Suggest the smallest useful change and what would overturn it. A click in a demo records a designer preference, never proof about customers.

If asked for a prototype, use the existing Remix Rule Lab when available. Use the specified project or run `path rule-lab` in the same mode. Treat a bundled lab as a template. For new work, copy it into the designer’s project outside the Remix checkout and give the copy its own browser storage key. Edit a connected original only on explicit request. Search within the file for `LAB:components` and `LAB:styles` to skip the embedded assets. Follow the registration contract there and add a named component with its own cases, sources and decision state. Preserve existing components and drafts. Generate interactions from the inspected system with fictional content and inert side effects. Mark simulations clearly. Check normal use, the counterexample, recovery, mobile layout, switching and saved choices. If a lab is unavailable, use a small standalone local preview.

Before styling any prototype, read [what not to do when prototyping](../../library/prototype-mistakes.md). Check the finished screen against it and fix what you find before showing it. The product’s own design system and explicit requests take priority over that list.

Show the discovery and how to try it. When asked about learning, contrast the product-only test with what each source added. Keep proposed guidance editable. Distinguish reusable component guidance from product-specific behavior and adopted rules. Do not change the reviewed system, publish or save lessons to the library without explicit agreement.

## Draft the rule from decisions

Give designers and agents the same editable rule in plain language. Separate three things, in this order.

- **Principle.** Say what the user wants to do and how the component should help. Give a default a designer could apply in another product. Keep screen names and specific button labels in the examples.
- **Examples.** Show the situation, the chosen treatment and what the user can do or might infer. For example, when two designs are equally good, style both choices neutrally so neither looks recommended.
- **Exceptions.** Name the condition that changes the default, what to do instead and when the default applies again. If no choice calls for an exception, say so. A difference in appearance alone need not change the principle.

In Rule Lab, let people preview a change before saving. Show which decisions shaped the principle and link each example or exception back to its scenario. Keep a narrow exception local. If choices conflict under the same conditions, surface the conflict for review. Preserve the designer’s own reasons separately from your interpretation. Build the draft and its copy from saved choices only. Recompute both when a choice changes or is removed, without overwriting manual edits. Keep evidence and verification steps separate from the rule.
