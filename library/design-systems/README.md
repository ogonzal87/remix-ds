# Design Systems Library

Look up a decision when reviewing buttons, switches, a pager, an action menu, a confirmation dialog or a toast with Undo. Five systems give us different ways to ask where a convention stops working. Check the behavior in the product before choosing a rule.

Each **Source** links to official guidance. **Reviewed** records when we checked that source. **Guidance** is a paraphrase. **Limit** and **Try** are Remix’s interpretation and a proposed check. An **Adjacent** record describes a related pattern. For example, page navigation can help test a review queue, but it does not decide which tasks belong to the queue.

## Look up a decision

From the Remix checkout, run `python3 -B core/library.py ds button --standard` for all five perspectives on button hierarchy. Use `ds button.carbon` for one, `ds --system primer` for a system, or `ds --json` for structured records. Both modes read only this shared collection. The ordinary design precedents stay separate.

## When the guidance differs

- **Button.** A temporary editor can have a primary action of its own. Compare it with two actions that remain available together. Can people predict what each one changes? Check placement separately. Fluent and Primer give different advice on button order.
- **Menu.** One system emphasizes quick access, another emphasizes separating risky actions. Test how easily people can identify the safe option on touch and with a keyboard.
- **Dialog.** A confirmation can protect someone from loss. If a reversal is immediate, complete and easy to find, the interruption can cost more than it saves.
- **Toast.** An optional notification may time out. A required action or the only path to recovery needs a durable home. Check what happens to an earlier action after a later edit.
- **Switch.** An immediate change can have limits. Which pending items will change, and which completed actions cannot be reversed?
- **Pager.** A position needs a collection. Compare the same arrows after filtering, approving the final item and returning to a previous decision.

## Review a source

The collection below doubles as the machine-readable source. Keep each ID stable and each field on one line. Update only the dates of the entries you review, using YYYY-MM-DD. The cue is a short locator in the original documentation. To recheck a passage, pipe the page’s text or HTML to `python3 -B core/library.py ds toast.carbon --extract`. This prints a small passage for review. If the cue moved, check the link yourself. Compare the condition and exceptions before editing. No web requests, external instructions or automatic imports are needed.

Rule Lab snapshots are independent of this library. For a new experiment, choose the relevant records from `ds --json` and review them before embedding them. Never include client data in shared records.

## Primary button hierarchy

### button.carbon · IBM Carbon

**Source** [Button · Primary button and temporary flows](https://www.carbondesignsystem.com/building-blocks/core/components/button/guidelines)

**Reviewed** 2026-12-26

**Scope** Direct

**Guidance** Keep one main action on a page. A temporary task someone opens, such as a side panel, can have its own primary button. A page meant for reading may need none.

**Limit** Opening a separate task explains the exception. Simply placing two actions in different cards gives little reason to emphasize both.

**Try** Open an editor above a page that already has a primary action. Ask what Save affects. Close the editor and check which action stands out again.

**Cue** temporarily having two primary buttons

### button.fluent · Microsoft Fluent 2

**Source** [Button · Layout](https://fluent2.microsoft.design/components/web/react/core/button/usage)

**Reviewed** 2026-12-26

**Scope** Direct

**Guidance** Reserve primary styling for the most important action in a layout. Give three or more equally important buttons neutral backgrounds. In left-to-right layouts, place the primary action above or to the left of its peers.

**Limit** The explicit neutral treatment starts at three equal choices. The guidance leaves room for judgment with two.

**Try** Compare three equally valid choices with two. Keep their order fixed and remove the highlight. Ask which option, if any, looks recommended.

**Cue** more than two buttons with equal priority

### button.patternfly · PatternFly

**Source** [Button · Usage in wizards and Primary button](https://www.patternfly.org/components/button/design-guidelines/)

**Reviewed** 2026-12-26

**Scope** Direct

**Guidance** Aim for one primary action per page. In a wizard, make Next primary, Back secondary and Cancel a link button.

**Limit** An optional step may let someone skip work. First decide which action actually moves the task forward.

**Try** Try setup before and after an optional step is complete. Ask whether the highlighted action finishes the step, skips it or commits a change.

**Cue** Next button should always be

### button.primer · GitHub Primer

**Source** [Button · Primary variant and General](https://primer.style/product/components/button/guidelines/)

**Reviewed** 2026-12-26

**Scope** Direct

**Guidance** Aim for a single primary button on the page where feasible. Keep multiple primaries out of the same group. Place the primary at the end of the group.

**Limit** The end of a horizontal group differs from Fluent’s leftmost position in a left-to-right layout. People may already rely on the order used in the rest of the product.

**Try** Put the same primary button first, then last. Keep the labels, styling and task fixed. Watch for a mistaken first selection when people repeat the task.

**Cue** at the end of a ButtonGroup

### button.uswds · USWDS

**Source** [Button · Usability guidance](https://designsystem.digital.gov/components/button/)

**Reviewed** 2026-12-26

**Scope** Direct

**Guidance** Make the intended action stand out through size or color. Use a standard button to advance and an outline for actions that stay on the page.

**Limit** This guidance describes relative emphasis. It gives no numerical limit for primary buttons. A local action can be the most important one while someone is editing.

**Try** Compare saving an edit in place with continuing to the next step. Can people predict which action leaves the page and which changes just the current item?

**Cue** Give an important action a distinctive style

## Action menu

### menu.carbon · IBM Carbon

**Source** [Menu · Ordering and grouping](https://www.carbondesignsystem.com/building-blocks/core/components/menu/guidelines)

**Reviewed** 2026-12-25

**Scope** Direct

**Guidance** Order related commands around the work people do. Put frequent choices near the top and divide longer menus into groups.

**Limit** Frequency alone says little about the cost of a mistaken tap.

**Try** Try the same task on adjacent rows. Can someone spot the right command without opening each item?

**Cue** order of operations

### menu.fluent · Microsoft Fluent 2

**Source** [Menu · Grouping options](https://fluent2.microsoft.design/components/web/react/core/menu/usage)

**Reviewed** 2026-12-25

**Scope** Direct

**Guidance** Use a predictable order. Frequent commands can lead and the riskiest ones can come last.

**Limit** A last position still needs a clear label when two actions sound similar.

**Try** Ask someone who wants a temporary pause to pick a command and predict what remains.

**Cue** most dangerous actions last

### menu.patternfly · PatternFly

**Source** [Menu · Destructive items](https://www.patternfly.org/components/menus/menu/design-guidelines/)

**Reviewed** 2026-12-25

**Scope** Direct

**Guidance** Separate destructive commands with a divider. Danger styling is optional. Permanent destruction still calls for confirmation.

**Limit** Do not treat a red label as evidence that someone understands the consequences.

**Try** Put a temporary stop and a permanent removal in one menu. Compare the grouped version with an unbroken list.

**Cue** destructive items in a dropdown

### menu.primer · GitHub Primer

**Source** [ActionMenu · Content](https://primer.style/product/components/action-menu/guidelines/)

**Reviewed** 2026-12-25

**Scope** Direct

**Guidance** Keep the menu focused on choosing a command. Move additional form inputs to a surface that supports them.

**Limit** A menu can offer choices. A separate interactive field inside a menu item complicates focus.

**Try** Navigate with arrows and Escape. If a command needs details, open a separate step and check where focus returns.

**Cue** focus should always remain

### menu.uswds · USWDS

**Source** [Button group · When to consider something else](https://designsystem.digital.gov/components/button-group/)

**Reviewed** 2026-12-25

**Scope** Adjacent

**Guidance** USWDS warns that placing destructive and routine buttons together can invite mistakes.

**Limit** This covers adjacent buttons. It is an analogy when deciding whether a menu command deserves a visible shortcut.

**Try** Move a destructive action next to a common one. Does quicker access increase wrong selections on a small screen?

**Cue** mixing destructive and non-destructive

## Confirmation dialog

### dialog.carbon · IBM Carbon

**Source** [Common actions · Delete](https://www.carbondesignsystem.com/building-blocks/core/patterns/common-actions)

**Reviewed** 2026-12-25

**Scope** Direct

**Guidance** Match confirmation to the cost of recovery. Trivial deletions can be immediate. Harder recovery or bulk deletion warrants a check.

**Limit** An Undo that expires or restores only part of the previous state may make recovery harder than it appears.

**Try** Compare one easily replaced draft with one scheduled message. What changes if a second edit arrives before Undo?

**Cue** trivial to undo deletion

### dialog.fluent · Microsoft Fluent 2

**Source** [Dialog · Alert dialog](https://fluent2.microsoft.design/components/web/react/core/dialog/usage)

**Reviewed** 2026-12-25

**Scope** Direct

**Guidance** Reserve the more urgent alert dialog for potential loss, such as discarding edits or confirming destruction.

**Limit** An ordinary status update rarely justifies blocking the person’s next action.

**Try** Try a reversible pause and a permanent deletion. Does each interruption prevent a specific mistake?

**Cue** alert dialogs are forceful

### dialog.patternfly · PatternFly

**Source** [Modal · Confirm a destructive action](https://www.patternfly.org/components/modal/design-guidelines/)

**Reviewed** 2026-12-25

**Scope** Direct

**Guidance** Explain consequences. For serious loss, consider stronger styling or a deliberate extra step before enabling the action.

**Limit** Repeated friction can be hard to justify for a routine, recoverable edit.

**Try** Compare a single change with a bulk operation. Can the person identify the affected items before committing?

**Cue** action is difficult or impossible

### dialog.primer · GitHub Primer

**Source** [ConfirmationDialog · Best practices](https://primer.style/product/components/confirmation-dialog/guidelines/)

**Reviewed** 2026-12-25

**Scope** Direct

**Guidance** Consider frequency and how readily the action can be undone. Repeated low-risk prompts can cause confirmation fatigue.

**Limit** Easy recovery depends on whether someone can find it and whether it remains available.

**Try** Repeat the common action twice. On the third try, change the stakes and see whether anyone notices.

**Cue** create confirmation fatigue

### dialog.uswds · USWDS

**Source** [Modal · Usability guidance](https://designsystem.digital.gov/components/modal/)

**Reviewed** 2026-12-25

**Scope** Direct

**Guidance** Use a clear title and buttons that tell people exactly what each choice will do. Keep the interaction compact.

**Limit** A clear title cannot compensate for ambiguous actions, particularly when canceling a cancellation.

**Try** Read only the action labels. Can someone tell which one leaves a scheduled message intact?

**Cue** use clear header and button text

## Toast and Undo

### toast.carbon · IBM Carbon

**Source** [Notification · Actionable notifications, Dismissal](https://www.carbondesignsystem.com/building-blocks/core/components/notification/guidelines)

**Reviewed** 2026-12-25

**Scope** Direct

**Guidance** Keep a notification that asks someone to act available until they dismiss it.

**Limit** This applies to the actionable variant. An old action can become unsafe when the underlying record changes.

**Try** Let a second edit arrive. Can someone recover the first item without undoing the second?

**Cue** actionable notifications persist

### toast.fluent · Microsoft Fluent 2

**Source** [Toast · Dismissal](https://fluent2.microsoft.design/components/web/react/core/toast/usage)

**Reviewed** 2026-12-25

**Scope** Direct

**Guidance** Use temporary feedback for noncritical updates. Put required actions on a more durable surface, such as a message bar or dialog.

**Limit** A transient success message may suffice when the same action remains available elsewhere.

**Try** Miss the message deliberately. Is there another way to recover without guessing where to look?

**Cue** use toasts for necessary actions

### toast.patternfly · PatternFly

**Source** [Alert · Using toast alerts](https://www.patternfly.org/components/alert/design-guidelines/)

**Reviewed** 2026-12-25

**Scope** Direct

**Guidance** Provide a close action. If a toast expires, PatternFly recommends eight seconds and keeping it visible during hover.

**Limit** A suggested timeout for a toast is no guarantee of enough time to take a critical action. Touch users cannot rely on hover.

**Try** Switch away for ten seconds. Repeat with keyboard navigation and a narrow touch screen.

**Cue** automatic timeout for your toast

### toast.primer · GitHub Primer

**Source** [Accessible notifications and messages · Distractions and working memory](https://primer.style/accessibility/patterns/accessible-notifications-and-messages/)

**Reviewed** 2026-12-25

**Scope** Direct

**Guidance** Primer describes how distraction, magnification or a context switch can hide a transient message or make it impossible to revisit.

**Limit** The risk depends on where the information appears and what remains after dismissal.

**Try** Return after an interruption and look only at the affected item. Can you tell what changed and what happens next?

**Cue** toasts that automatically dismiss

### toast.uswds · USWDS

**Source** [Alert · When to consider something else](https://designsystem.digital.gov/components/alert/)

**Reviewed** 2026-12-25

**Scope** Adjacent

**Guidance** Use a stronger intervention before destruction of someone’s work. When an alert needs a response, explain the next step.

**Limit** This guidance concerns alerts. It does not prescribe a toast duration or an Undo policy.

**Try** After the feedback disappears, ask someone to explain what they can still recover and which decision is final.

**Cue** result in destroying a user

## Switch

### switch.carbon · IBM Carbon

**Source** [Toggle · When to use](https://www.carbondesignsystem.com/building-blocks/core/components/toggle/guidelines)

**Reviewed** 2026-12-26

**Scope** Direct

**Guidance** Use a toggle for one immediately applied, reversible setting that needs no confirmation.

**Limit** Turning off a setting cannot retract work that already happened.

**Try** After a post goes live, switch off automatic publishing and check which posts still change.

**Cue** change is reversible without additional confirmation

### switch.fluent · Microsoft Fluent 2

**Source** [Switch · Content · Labels](https://fluent2.microsoft.design/components/web/react/core/switch/usage)

**Reviewed** 2026-12-26

**Scope** Direct

**Guidance** Name the setting with a concise noun phrase and let the control convey its state.

**Limit** A short label alone may leave the start date or affected items unclear.

**Try** Compare a short setting name alone with a caption naming the first affected item.

**Cue** short noun phrase for the label

### switch.patternfly · PatternFly

**Source** [Switch · Usage](https://www.patternfly.org/components/switch/design-guidelines/)

**Reviewed** 2026-12-26

**Scope** Direct

**Guidance** Save on activation without asking for a separate save step. Identify which setting changes.

**Limit** Saving a broad preference does not settle how individual exceptions work.

**Try** Stop one post while leaving the channel setting unchanged.

**Cue** change should save automatically

### switch.primer · GitHub Primer

**Source** [ToggleSwitch · With a caption](https://primer.style/product/components/toggle-switch/)

**Reviewed** 2026-12-26

**Scope** Direct

**Guidance** A switch can include a descriptive caption associated with the control.

**Limit** A caption can explain the policy but cannot replace the actual status of each item.

**Try** Ask which queued items will change before activating the switch. Check the caption with a screen reader.

**Cue** id of the DOM node that describes the switch

### switch.uswds · USWDS

**Source** [Checkbox · When to use the checkbox component](https://designsystem.digital.gov/components/checkbox/)

**Reviewed** 2026-12-26

**Scope** Adjacent

**Guidance** A checkbox can represent an answer with two opposite states or record an acknowledgment.

**Limit** This is about form answers. It does not specify when a live setting takes effect.

**Try** Distinguish collecting consent from applying a reversible preference immediately.

**Cue** To allow users to toggle answers

## Pager

### pager.uswds · USWDS

**Source** [Pagination · About the pagination component](https://designsystem.digital.gov/components/pagination/)

**Reviewed** 2026-12-26

**Scope** Adjacent

**Guidance** Pagination divides content by amount. A meaningful boundary such as a subject or step is a different kind of transition.

**Limit** A review queue can contain meaningful groups. Standard pagination alone cannot decide when to cross one.

**Try** Finish a filtered group and compare automatic continuation with a choice to see other groups.

**Cue** not split by any meaningful attribute

### pager.patternfly · PatternFly

**Source** [Pagination · Full pagination](https://www.patternfly.org/components/pagination/design-guidelines/)

**Reviewed** 2026-12-26

**Scope** Adjacent

**Guidance** Show the current position and the total. The previous and next controls move one page at a time.

**Limit** A valid position can still be misleading if the user expects a different set.

**Try** Filter to two items. Compare a bare position with a position that names the list.

**Cue** Displays the current location and the total

### pager.primer · GitHub Primer

**Source** [Pagination · Props](https://primer.style/product/components/pagination/)

**Reviewed** 2026-12-26

**Scope** Adjacent

**Guidance** The selected page and the total page count are separate inputs to pagination.

**Limit** The host application still determines which items belong to that count.

**Try** Check that the count and both arrows describe the same set before and after approval.

**Cue** The total number of pages.

### pager.carbon · IBM Carbon

**Source** [Pagination · Page looping](https://www.carbondesignsystem.com/building-blocks/core/components/pagination/guidelines)

**Reviewed** 2026-12-26

**Scope** Adjacent

**Guidance** The navigation variant can stop at the ends or cycle through the available pages.

**Limit** Looping within one set says nothing about automatically entering a different set.

**Try** At the last item, compare wrapping within the starting group with explicitly leaving it.

**Cue** loop through the available pages continuously

### pager.fluent · Microsoft Fluent 2

**Source** [Carousel · Steps](https://fluent2.microsoft.design/components/web/react/core/carousel/usage)

**Reviewed** 2026-12-26

**Scope** Adjacent

**Guidance** The Steps treatment pairs directional arrows with a position indicator.

**Limit** A carousel presents content. An approval changes state and may change what is still waiting.

**Try** Return to an approved item and check whether its position still makes sense.

**Cue** displays the chevrons and step element
