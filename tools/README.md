# Rule Lab

The skill works with a brief alone. Rule Lab is an optional companion that runs in a browser. Open the local [Rule Lab](rule-lab/index.html) file. It uses Postpetal, a fictional campaign planner. Its sample content is a simulation.

Rule Lab keeps choices and draft guidance in this browser when storage is available. Its reference links open external sources only when you follow them.

| Tool | What it does | How the skill uses it |
| --- | --- | --- |
| Rule Lab | Try component rules in context and draft guidance. | `remix-ds` uses `path rule-lab` to locate the lab when asked for a prototype. Each component maintains its own state and source notes. |

## Try a rule

Choose **Button**, **Switch**, **Pager** or **Undo**. Each scenario is independent. Try the controls in the simulation, then change the treatment. **What the library added** shows the starting question, which source changed the test and where that source stops. The supporting notes link to official sections and flag analogies.

**Preview rule** shows how the current choice would change the principle. **Add to rule** saves that choice. Open **Your rule** to revisit examples and exceptions, see the decisions behind the draft or edit a separate copy. Replay resets only the simulation. Where two conditions are available, you can keep a different decision for each. These drafts reflect design choices, with no claim of customer validation.

## Connect your own copy

Both modes can use the bundled copy. In Personal mode you can point Remix to your own copy instead. Replace the example path with a real HTML file.

```sh
python3 -B install.py --personal --rule-lab "/path/to/rule-lab/index.html"
python3 -B core/library.py status
```

The lookup first checks your connection in Personal mode. Otherwise it resolves the bundled `tools/rule-lab/index.html`. A connection identifies a file. It never launches or changes a tool on its own.

Without the tool, Remix Design Systems can build a small standalone example on request. To remove a connection use `python3 -B install.py --disconnect rule_lab`. This leaves the connected file untouched.
