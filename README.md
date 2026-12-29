# Remix Design Systems

**Remix Design Systems is an AI partner for testing component rules.**

Point it at a component, its guidance and where it is used. It finds a rule worth questioning, compares the current behavior with a credible alternative and tells you whether the rule should stand, change or allow an exception. It draws on a [library of design system decisions](library/README.md) and on [component guidance from five design systems](library/design-systems/README.md). You can add to the first.

Remix Design Systems is part of Remix, a small family of AI design partners. [Remix Product](https://github.com/ogonzal87/remix-product) explores product ideas, [Remix Brand](https://github.com/ogonzal87/remix-brand) explores visual directions and [Remix Design Systems](https://github.com/ogonzal87/remix-ds) tests component rules. Each one is a separate download with its own library.

## How it works

Remix Design Systems is two skills and a library of notes. A skill is a plain text file of instructions for your AI. The library holds 26 decisions distilled from interviews, articles and one pattern library, and you can add your own.

1. **Get it.** Download this repository. Attach one file to a chat app, or run one command for a coding agent. Both are described below.
2. **Bring a brief.** Type “Use remix-ds” and name a component or a rule, or ask it to find one worth testing.
3. **Get a challenge.** Remix Design Systems reads the guidance, the component and its real uses. It names the tension, compares the current behavior with a credible alternative and gives the strongest reason to keep the original rule.
4. **Riff and test.** Change a condition and see whether the recommendation reverses. Ask for a small prototype to try the rule in context. You decide what becomes guidance.
5. **Add your own notes.** Give `remix-ds-distill` an interview or article you saved. It lists the decisions worth reusing, you pick the ones you want, and it saves those to a private library on your computer.

## Set up

Pick the row that matches how you work.

| You use | Set up | Start with |
| --- | --- | --- |
| ChatGPT, Claude, Grok, Gemini or another chat app | Attach [chat/remix-ds.md](chat/remix-ds.md) to a conversation or project. No installation. | “Use remix-ds” |
| Codex | Run the installer below. | `$remix-ds` |
| Claude Code | Run the installer below. | `/remix-ds` |
| Grok Build | Run the installer below. | `/remix-ds` |
| Gemini CLI | Run the installer below. | “Use remix-ds” |
| Another agent that reads `SKILL.md` folders | Run the installer with `--skills-dir "/path/to/its/skills"`. | Name the skill |

The chat file holds both skills and the shared library in one document. A chat app cannot save to your computer, so Distill shows its result there without saving it. To keep your own library, use a coding agent.

### Install for coding agents

Keep the complete folder where you want the installation to live. The installer links both skills to this copy, so they stay next to the library they read. Use Python 3.9 or newer on a system that supports directory symlinks. The installation has been tested on macOS and Linux. It needs no package download, API key or server. You still need an AI agent to use the skills in conversation.

From the folder containing `install.py`, run these commands.

```sh
python3 -B install.py
python3 -B core/library.py status
```

On a new installation expect `standard | 26 shared | 0 private | 26 total`. Open a fresh conversation in your agent. If your current session still shows the old list, restart the client.

## Try it

> Use remix-ds. Trace what Undo restores after deleting a scheduled item. Compare the product behavior with relevant guidance and show me the exception that matters.

| Skill | When to use it | A question you can ask |
| --- | --- | --- |
| [Design Systems](skills/remix-ds/SKILL.md) · `remix-ds` | Inspect a component in use and test where its rule holds or needs an exception. | Should every draft in the queue have a prominent Approve button? |
| [Distill](skills/remix-ds-distill/SKILL.md) · `remix-ds-distill` | Add reusable decisions from a source you select to your [library](library/README.md). | What did this designer try, why did they change it and where would it fail? |

[Rule Lab](tools/README.md) is an optional browser companion. The skill works without it.

### Compare component guidance

The [Design Systems Library](library/design-systems/README.md) covers primary button hierarchy, action menus, confirmation dialogs, toasts, switches and pager navigation across five systems. It works offline and stays separate from personal notes. Run `python3 -B core/library.py ds button --standard` for button hierarchy. Try `ds switch` or `ds pager` for related comparisons. Each scenario in Rule Lab separates what the library contributed from decisions the designer still owns.

## Add your own notes

The shared library is a starting point. Your own curated notes make it yours. This needs a coding agent, because the notes are saved on your computer.

Run this once from this folder.

```sh
python3 -B install.py --personal
```

Then hand Distill a source you saved.

> Use remix-ds-distill. Read the attached interview. Save useful decisions in my private library. Tell me which ones could change my next design and where they might fail.

Provide a source file with its original URL and labeled timestamps or Markdown headings. Distill checks each [note](library/schema/decision.md) against that file before saving, so every claim points to a passage you can open. Your notes live in `~/.remix/library/`, outside this folder, and are never uploaded or added to the shared library. If you install more than one Remix repository, they share that private library, so a note you save from one is available to the others. A new decision appears on the next lookup. Saving a clip never means you endorse it.

There are two modes. **Standard** uses the [shared library](library/README.md) alone. **Personal** adds your notes and optional design principles. Ask “Use only the public library for this brief” whenever you want a Standard run.

### Connect existing notes

This step is optional. Give the installer the paths you want to use. Supply either option or both. Your files stay where they are.

```sh
python3 -B install.py --personal --inbox "/path/to/clips" --judgment "/path/to/principles.md"
```

The note and inbox must live outside this checkout. The reader uses the text below a heading called **Working principles** until the next heading. Start each principle with a bold phrase, followed by its reasoning or an exception.

```md
## Working principles

**Let people protect a detail while exploring.** Test whether the detail still works in a new format.
```

Ask “What did you borrow from me?” to distinguish your preferences from other people’s decisions and the agent’s interpretation. Distill keeps personal judgment separate from evidence.

### Verify the scope

```sh
python3 -B core/library.py status
python3 -B core/library.py index --standard
python3 -B core/library.py show systems/write-the-real-content-before-choosing-cards-or-a-table --standard
python3 -B core/library.py find "component" --standard
```

Pass `--standard` or `--personal` after a command for one lookup. Run `python3 -B install.py --standard` to change the default without deleting your library. Run `python3 -B install.py --personal` to switch back. Standard skips personal notes and inboxes. It cannot erase information already shared with an agent.

## Publish a note to this library

This is for maintainers. Ask Distill to publish, from a git clone of this repository.

> Use remix-ds-distill. Read the attached clip and publish the design systems decisions to the shared library.

Distill first lists the notes in the chat, numbered, and waits for you to pick. It writes only your picks in the shared format, updates the index, rebuilds the chat file, runs the tests and opens a pull request. Nothing reaches the main branch until you merge it. If a decision belongs to another Remix library, Distill says so and continues there when you have a clone of it.

## Where things live

| Location | What belongs there |
| --- | --- |
| [library/](library/README.md) | Shared decisions, source links, disciplines and the digest format. |
| [core/](core/guide.md) | One lookup and one set of rules for applying evidence. |
| [skills/](skills/) | Design Systems and Distill. |
| [chat/](chat/remix-ds.md) | One generated file for chat apps. |
| [tools/](tools/README.md) | Rule Lab, plus instructions for connecting your own copy. |
| `~/.remix/` | Your own `library/` and `settings.json`. This workspace lives outside the checkout. |

The installer links the skills into `~/.agents/skills/`, which Codex, Grok Build and Gemini CLI read, and `~/.claude/skills/` for Claude Code. You can set `CLAUDE_CONFIG_DIR` and `REMIX_HOME` to absolute paths before installing. Keep those environment variables consistent when you run it.

Lookup runs locally. In Personal mode the agent can see private summaries and the passages it requests. Keep private drafts, source files and personal settings outside the checkout. Back up your private workspace and original notes separately.

## Update and verify

Update the complete checkout in place and rerun `python3 -B install.py`. Existing links and personal settings are preserved. If a different skill already occupies a destination, the installer stops before creating any links.

After changing a skill, the guide or the shared library, run `python3 -B core/chat.py` to rebuild the chat file.

Run `python3 -B -m unittest discover -s tests -v` from this folder to exercise a fresh installation, isolated libraries and updates using fictional data.

## Reuse

The original software, skills and Rule Lab use the [MIT license](LICENSE). The shared decision notes, their index metadata and the READMEs use [CC BY 4.0](LICENSES/CC-BY-4.0.txt). See [credits and scope](NOTICE.md) for attribution, font and image licenses, and third-party exclusions.
