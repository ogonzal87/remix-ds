# How can people tell what the AI did?

These notes paraphrase Emily Campbell’s [Shape of AI](https://www.shapeof.ai/), a pattern library for AI interfaces, read in December 2026. It is one designer’s judgment, illustrated with products as they looked around 2025. We did not check those products. Count every note here as one source.

## Mark AI work until a person takes it over

**Source summary** Campbell recommends a visible difference between generated and human content in products that mix them, removed when someone accepts or replaces it. In the site’s examples, LogicGate drops the AI symbol after a person confirms a field, and iA Writer keeps AI text grey until it is revised. [Emily Campbell · Auto-fill, distinguishing filled fields](https://www.shapeof.ai/patterns/auto-fill) [Emily Campbell · Disclosure](https://www.shapeof.ai/patterns/disclosure) [Emily Campbell · Footprints](https://www.shapeof.ai/patterns/footprints)

**Remix’s take** The useful mark says “nobody has checked this yet.” That makes it a state with an exit, like unread. A permanent badge says where the text came from and nothing about whether to trust it.

**Try** a form with six fields filled by AI, two of them wrong. Compare a permanent AI badge with a mark that clears on confirmation. Watch whether people check each field or clear all the marks at once. If your policy requires a permanent record, keep it in the item’s history as well.

## Name the action instead of adding a sparkle

**Source summary** Campbell reports that sparkles, wands and purple have become loose signs for AI with no settled meaning. The advice is to pair icons with text, use familiar metaphors such as a pencil for editing, never rely on color alone and say what happened, as in “Summarized with AI.” AI features highlighted today may be ordinary ones later. [Emily Campbell · Iconography](https://www.shapeof.ai/patterns/iconography) [Emily Campbell · Color](https://www.shapeof.ai/patterns/color) [Emily Campbell · Disclosure, labeling the action](https://www.shapeof.ai/patterns/disclosure)

**Remix’s take** If the same sparkle means generate, edit and summarize, it only tells people which team built the button. A separate AI color token also has a removal cost once most features use AI.

**Try** covering the labels on every AI button in your product and asking someone what each one does. Replace the failures with a verb and an ordinary icon. Keep the AI mark only where knowing about the AI would change what a person does next.

## Link each claim to the passage behind it

**Source summary** Campbell warns that citations make an answer look authoritative even when it misreads its source. Specific claims should point to the exact passage, with a preview on hover. Missing sources should be stated. When AI combines several sources, quoted evidence should look different from the model’s own conclusions, and weak support should be labeled. [Emily Campbell · Citations](https://www.shapeof.ai/patterns/citations) [Emily Campbell · References](https://www.shapeof.ai/patterns/references) [Emily Campbell · Synthesis](https://www.shapeof.ai/patterns/synthesis) [Emily Campbell · Summary](https://www.shapeof.ai/patterns/summary)

**Remix’s take** A citation component has three jobs that a plain link does not. It shows the passage, admits when the passage is gone and stays off the sentences the model made up on its own. Hover also needs an equivalent for touch and keyboard.

**Try** an answer with five citations where one source does not support its claim. Compare links to whole documents with links that show the passage. Measure how many people find the bad one, and how many never open any.

## Replace the blanket warning with the thing to check

**Source summary** Campbell questions whether the usual line saying AI can make mistakes changes anyone’s behavior, given how often people see it. A specific note, such as asking someone to check the dates, gives them something to do. The site advises assuming that warnings will be ignored. [Emily Campbell · Caveat](https://www.shapeof.ai/patterns/caveat)

**Remix’s take** A sentence that appears under every answer carries no information about this answer. If the system cannot say what might be wrong, fixed small print will not make up for it.

**Try** three versions of a generated invoice summary, with a general warning, a note naming the field to check and no warning. Put an error in that field and another somewhere else. A specific note could pull attention away from the second error.

## Let the avatar report state before character

**Source summary** Campbell gives an assistant’s avatar three jobs, which are showing state, identifying who is acting and shaping trust. People need to know when it is listening, working or waiting. A realistic face or a human name can promise more ability than the product has, so a name should come with a clear AI label. [Emily Campbell · Avatar](https://www.shapeof.ai/patterns/avatar) [Emily Campbell · Name](https://www.shapeof.ai/patterns/name) [Emily Campbell · Personality](https://www.shapeof.ai/patterns/personality)

**Remix’s take** Teams tend to start with the face. The part a system has to maintain is the set of states, and it must still work at 16 pixels, with reduced motion and with sound off.

**Try** designing the listening, working, waiting and failed states with a plain circle first. Show each one for two seconds and ask what the assistant wants. Add the character afterwards and check that the answers hold.
