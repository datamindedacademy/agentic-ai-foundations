# Agentic AI foundations: slide outline

> This outline and the deck generated from it were created with the help of AI (Claude).

This outline is the source of truth for the deck. The process is always:

1. Change the content here.
2. Convert the outline into `slides.md` (one `##` here = one slide there, same order, same number).
3. Render and review the slides.

Never edit `slides.md` without changing the outline first.

Fields per slide:

- **Section**: the chapter the slide belongs to
- **Timeline**: the key of the milestone on the timeline strip at the top of the slide (`turing` to `turing2`, see `theme/components/DmTimeline.vue`). Goes to `timeline:` in the frontmatter. Omitted outside the timeline part.
- **Type**: `Cover`, `Agenda`, `Section divider`, `End`. Omitted for content slides.
- **Title**: the action title shown on the slide, a full sentence with the takeaway
- **Narrative**: what the presenter says. Goes into the speaker notes.
- **Visual**: what appears on the slide (layout, cards, chat, image, table). Only what is listed here goes on the slide.
- **Linked content**: decks, slides, articles, talks and docs to draw from. The strongest 1-3 also go into the source line on the slide.
- **TODO**: open questions and gaps. Go into the speaker notes.
- **Hidden**: `yes` when the slide stays in the deck but is skipped in the presentation and the PDF (`hide: true` in `slides.md`).

Images live in `public/img/`, avatars in `public/avatars/`. Course context lives in `meta.md`.

Markers:
- `[added]`: added by Claude, sourced from the Dataminded knowledge hub unless stated otherwise. Remove the marker once you accept it.
- `[verify]`: not found in the knowledge hub, comes from general knowledge or a public product page. Check before using.

This is a first version. Every slide below was drafted by Claude from the original bullet outline (kept in the chapter structure), so all Titles, Narratives and Visuals count as `[added]` until reviewed.

---

## 1. Agentic AI foundations

- **Type**: Cover
- **Title**: Agentic AI foundations
- **Visual**: Subtitle "See through the hype: what agentic systems are and how they work". Top-right label "AI Academy". Small disclaimer at the bottom right: "This deck was created with the help of AI (Claude)."

---

## 2. Who am I (Stefan)

- **Section**: Introduction
- **Title**: Who am I
- **Narrative**:
  - `[added]` Short intro, one minute, same format as Jonny's intro before the lab (slide 49). Who I am, what to ask me about, the AI tools I use every day and one fun fact.
- **Visual**: `[added]` Same layout as slide 49. Left: portrait (placeholder circle until the photo is in public/img). Right: "Stefan Van Raemdonck", role line; label "Ask me about" with smaller chips (Data products, Databricks, Data strategy, Cars, Semiconductors, 3D printing, Airplanes); label "AI I use every day" with chips (Phosphor icon + name); label "Fun fact" and one line. No logos.
- **TODO**: Stefan to fill in: photo (cut-out PNG like public/img/jonny2.png), role and start year, 3-4 "Ask me about" topics, 3-4 everyday AI tools, fun fact.

---

## 3. The week

- **Section**: Introduction
- **Title**: The week: where each topic gets its depth
- **Narrative**:
  - Overview of the week: where the topics of this session come back in depth. The same slide returns near the end. Today is the morning of day one. We start with the foundations and build a small harness of our own.
  - Monday afternoon and Tuesday morning: context engineering, including RAG and building with MCP and skills. This is where the context window, tools and MCP from this session get hands-on.
  - Tuesday afternoon: Talk to your data, with the roles and the difficulties we just touched on.
  - Wednesday: agent evaluation in the morning, agents in production in the afternoon: tracing, cost, security and gateways.
  - Thursday morning: agentic SDLC, the coding agents and the software life cycle from the last section. Thursday afternoon and Friday morning: the capstone, where you build your own agent. Friday afternoon: outlook and hot topics.
- **Visual**: A dashed label "To be checked" in the header row. A week grid: columns Mon to Fri, rows Morning and Afternoon. Monday morning "Agentic AI foundations and your own harness" is highlighted in navy with the label "You are here". Cells: Mon afternoon Context engineering and RAG; Tue morning Context engineering: MCP and skills; Tue afternoon Talk to your data; Wed morning Agent evaluation; Wed afternoon Agents in production; Thu morning Agentic SDLC; Thu afternoon and Fri morning Capstone (purple outline); Fri afternoon Outlook and hot topics. Below, a muted line: "Context engineering runs from Monday afternoon to Tuesday morning. The capstone runs from Thursday afternoon to Friday morning."
- **Linked content**:
  - [Agentic AI Engineering Bootcamp](https://www.dataminded.com/academy/agentic-ai-bootcamp), dataminded.com
  - Notion: AI Engineering School, Modules (older draft of the week) and the logbook entry "AI Academy: week schedule and module planning" (3 November 2026)
- **TODO**: `[verify]` the exact slots. The grid follows the module team meeting of 3 November (hours per module, capstone Thursday afternoon to Friday morning, outlook on Friday afternoon). The older draft in Notion has the capstone on Friday and hot topics on Thursday afternoon. The public page lists five days, 30 November to 4 December 2026 in Leuven, without a day-by-day schedule.

---

## 4. Some examples

- **Section**: Dataminded examples
- **Type**: Section divider
- **Title**: Some examples
- **Visual**: Section divider with the title and the subtitle "Two agents we built in practice".
- **Narrative**: Before the theory, two real examples of agentic AI that we built, so you have something concrete to hang the concepts on.

---

## 5. Example 1: Slack shares to Knowledge Hub

- **Section**: Dataminded examples
- **Title**: An agent turns Slack shares into curated knowledge
- **Narrative**:
  - A word on 'agent' here: this one sits at the simple end. The steps are mostly fixed and the LLM does the reading and judging inside them. Later in the session we see agents that choose their own steps.
  - At Dataminded colleagues share talks, articles and tools in Slack all day. The post by Kris Peeters on a talk by Kent Beck is a typical case: a link, a short comment, a thread with seven replies, and Jelle De Vleminck adding his notes from the talk. In a busy channel such a post scrolls out of sight within days.
  - The agent turns this stream into a curated library. It reads the channel for shared links, opens each link and reads the content, writes a short summary, gives the post a type, such as Tool or Learning, adds tags for themes and technologies, and publishes a card on the External Content page of our Knowledge Hub. Each card shows the source and the date, the title, the summary, how many replies and reactions the post got and who shared it, so the discussion stays attached. The page has search and filters.
  - This is a good job for an agent. The work is reading and judging: what is this, who is it for, which two sentences matter. It repeats for every post, and a mistake is cheap to fix, because a card can be edited or removed. The same profile appeared on the business process slides.
  - The building blocks are the ones in this module: tools to read Slack and fetch pages, instructions on what a good summary and a good set of tags look like, and a person who can correct a card.
- **Visual**: Two screenshots with an agent in between, each on its own click. Left, the Slack screenshot (`img/slack-shares.png`, from `images/slack.png`): Kris Peeters shares a talk by Kent Beck, Jelle De Vleminck replies in the thread with notes, caption "1. Slack: colleagues share talks and articles and discuss them in threads". In the middle, inside a card, a robot icon, "Agent" and four steps: reads shared links, summarises the content, adds a type and tags, publishes a card, with an arrow to the right. Right, the Knowledge Hub External Content page (`img/knowledge-hub-external.png`, from `images/knowledge hub.png`), caption "2. Knowledge Hub: one card per share: summary, tags and the discussion count".
- **Linked content**:
  - Dataminded Knowledge Hub, External Content page (internal)
- **TODO**: `[verify]` how the agent runs (schedule, tools, who reviews) and which types and tags it assigns. The screenshots show internal content and colleagues by name.

---

## 6. Example 2: the knowledge agent

- **Section**: Dataminded examples
- **Title**: Agentic AI in production: meet the knowledge agent
- **Narrative**:
  - The knowledge agent is an AI assistant we built for a research organisation, to replace their earlier tool Guru. It has to do two things that pull in opposite directions. Users want to find relevant information easily. the organisation wants information to stay as closed as necessary and as open as possible.
  - The solution looks simple on paper. A researcher asks a question in Teams or Copilot. The request passes an API gateway and a firewall and reaches the agent orchestration, which calls the LLM. The agent has one tool, a retrieval API. Before it returns anything, it asks a separate document authorisation service whether the user may see the document. Underneath sits the data layer: state for memory, vectors and raw data for knowledge, and on the side agent tracing for monitoring.
  - The agent orchestration is the dark box, one box in the picture. Later we split the agent into the LLM and the harness around it. Everything around it is engineering: making the system scalable, secure, connected to the data platform, observable and reachable from Microsoft clients. The team's own summary: GenAI is 80% engineering. The full architecture comes back in the session Agents in production.
  - The second half of the work is users. Two test sessions with users shaped the product. After the first session in January we added HR data and improved retrieval and the agent. We tested again in March. A plan for testing and a structured way to collect feedback matter as much as the model.
- **Visual**: The requirement pills are visible when the slide appears; the architecture diagram comes in on the first click and the 80% box on the second. 1. Two requirement pills side by side: "Users: easily find relevant information" and "Organisation: keep information as closed as necessary, as open as possible". 2. The production architecture diagram from slide 9 of the Agents in production deck: actor and client (Teams / Copilot 365) as entrypoint, ingress (API gateway, firewall), the agent orchestration (dark box) with the LLM endpoints, the retrieval API as the tool with the document authorisation service (access control), and underneath observability (agent tracing) and the data layer (state, vectors, raw data). 3. On one click, a navy bar: a big "80%" with "of the work is engineering: scalable, secure, connected to data, observable". The feedback loop (January session, improve, March session) was removed.
- **Linked content**:
  - Knowledge agent case study, Dataminded Google Slides deck (internal): requirements slide, architecture slide, feedback slides
- **TODO**: `[verify]` that we may show the architecture in a training. The diagram is taken from slide 9 of the Agents in production deck. `[verify]` with whoever owns the client relationship that the 80% figure may be shown; the Agents in production deck has nothing on it. That deck still calls the example "Atlas" and may be renamed to match.

---

## 7. How this deck is generated

- **Section**: Dataminded examples
- **Title**: This deck was created with the help of AI
- **Narrative**:
  - We built this deck with Claude Code, Slidev and a skill that holds the workflow. The result is the deck you are looking at: the slides at the bottom are a selection of its own pages, rendered by Slidev.
  - Step 1, the outline. For every slide we write a section in outline.md: the title, what we say, what is on the slide, the sources and open questions. A short meta file holds the course goals. The outline is the source of truth. The rule is plain: change the outline first, never edit the slides on their own.
  - Step 2, Claude Code builds the slides. The project skill academy-slides is the workflow written down: one outline section becomes one Slidev slide, which layouts and components the Dataminded theme offers, and the order of the steps. The writing skills add the rules for action titles, one message per slide and the tone of voice. MCP servers bring the sources: the Knowledge Hub for talks, blogs and courses, and Google Slides for earlier decks. Slidev turns the Markdown into slides with Vue components.
  - Step 3, the review loop. A Python script checks that every outline section appears as one slide, in the same order and with the same title. Playwright takes screenshots of the rendered slides, so we see text that runs into the source line or a layout that breaks. We review slide by slide and give feedback in chat, for example make the title one line, put the cards under each other or swap two columns.
  - What this shows: the agent does the repeatable work, a script checks it, and a person reviews it. Nothing here replaces the review. Facts such as the harness landscape on the later slides still carry a verify marker until we have checked them. The deck carries a disclaimer that AI helped to create it.
- **Visual**: Three cards in a row with an arrow between them, each on its own click, without logos. The cards hold only their headings, no body text; the details live in the speaker notes. Card 1 "1. We write an outline", card 2 "2. Claude Code builds the slides", card 3 "3. We review in a loop". On the fourth click a row "Tools used" with the logos, because most tools serve several steps: Markdown, Claude Code, Slidev, MCP, Google Slides, Python and Playwright. On the fifth click, under the caption "The result: a selection of the slides, rendered by Slidev", a mosaic of 36 slides of this deck in nine columns and four rows (`img/deck-mosaic.png`). Logos from Simple Icons and Slidev. The mosaic is a screenshot of this deck, rebuild it when the slides change.
- **Linked content**:
  - `[added]` AI Academy repository: `README.md`, `Foundations/outline.md` and the project skill `.claude/skills/academy-slides` (outline format, theme, `check_sync.py`, `contact_sheet.py`)
  - [Slidev](https://sli.dev), the slide framework with the local Dataminded theme in `theme/`

---

## 8. A timeline of AI

- **Section**: Timeline
- **Title**: How did we get here?
- **Type**: Section divider
- **Narrative**:
  - From here to the end of the agents part the story is one timeline. A strip at the top of every slide shows where we are. Each milestone solves a problem that the previous one left open, and creates the next problem.
  - The strip grows from slide to slide: milestones we have not reached yet are not shown.
  - Watch the top right as well: after the last click of a slide a key concept callout appears with the terms to remember, like machine learning here.
- **Visual**: Subtitle "From the Turing test to agents, one problem and one solution at a time". On one click, top right as on the content slides, an example of the key concept callout ("Machine learning") with the caption "A term to remember" to its left.

---

## 9. The Turing test

- **Section**: Timeline
- **Timeline**: turing
- **Title**: Turing asked whether a machine can pass as a human
- **Narrative**:
  - 1950: Alan Turing publishes "Computing Machinery and Intelligence" and opens with the question "Can machines think?". Instead of arguing about what thinking is, he replaces the question with a game.
  - The imitation game, now called the Turing test: an interrogator chats in writing with two hidden parties, a human and a machine, and has to tell which is which. If the interrogator cannot, the machine passes.
  - Turing's own example question: "Please write me a sonnet on the subject of the Forth Bridge." The machine in his paper answers "Count me out on this one. I never could write poetry."
  - The test measures behaviour, not understanding. Keep that in mind when we get to ChatGPT. In 1956 the Dartmouth workshop gives the field its name: artificial intelligence.
- **Visual**: Left, the diagram of the Turing test from Wikipedia (`img/turing-test-diagram.png`, Juan Alberto Sánchez Margallo, CC BY 2.5): A is the machine, B the human, C the interrogator, who only sees written answers, with a caption. In the middle, the written chat through a screen with the speech bubbles, on the first click: the question "Please write me a sonnet on the subject of the Forth Bridge." and the answer "Count me out on this one. I never could write poetry." Right, a small portrait of Alan Turing (`img/alan-turing.jpg`, Elliott & Fry, 1951, public domain) with the caption "Alan Turing, 1951". On the second click a navy statement below: "If the interrogator cannot tell which is the machine, the machine passes."
- **Linked content**:
  - `[added]` Turing, [Computing Machinery and Intelligence](https://academic.oup.com/mind/article/LIX/236/433/986238) (Mind, 1950)
  - `[added]` [Turing test](https://en.wikipedia.org/wiki/Turing_test), Wikipedia
  - Images: [Turing test diagram](https://commons.wikimedia.org/wiki/File:Turing_test_diagram.png) (Juan Alberto Sánchez Margallo, CC BY 2.5) and [Alan Turing, 1951](https://commons.wikimedia.org/wiki/File:Alan_turing_header.jpg) (Elliott & Fry, public domain)
- **TODO**: The group will share resources on the Turing test. `[verify]` the sonnet exchange against the paper.

---

## 10. The perceptron

- **Section**: Timeline
- **Timeline**: perceptron
- **Title**: The perceptron learned from examples back in 1958
- **Narrative**:
  - 1958: Frank Rosenblatt at Cornell presents the perceptron. The first version was a machine, the Mark I Perceptron, with 400 photocells that learned to recognise simple shapes.
  - The idea is one artificial neuron. Every input is multiplied by a weight, the results are added, and if the sum passes a threshold the output is yes, otherwise no.
  - The learning rule is the new part. Show an example. If the answer is wrong, nudge the weights towards the right answer. Repeat for every example. Nobody writes a rule: the weights are the rule.
  - The press promised a machine that would walk, talk and reproduce itself. In 1969 Minsky and Papert showed that a single perceptron cannot learn something as simple as XOR, and neural networks fell out of fashion.
  - Networks with several layers fix that limit, but they need far more compute and data than existed. The building block of every neural network today, the neuron with weights that learn, was invented in 1958 and then waited decades for both. A long gap between idea and impact is a pattern we will see again on this timeline.
- **Visual**: Two steps, each on its own click. 1. A neuron diagram from left to right: three inputs x1, x2, x3, each with a weight w1, w2, w3 on its line, a circle with a sum sign and a threshold, and one output "yes / no". 2. A light card below, in the style of the other cards: "The building block of every neural network is from 1958. It waited decades for compute and data." The learning rule (wrong answer: nudge the weights, repeat for every example) is only in the narrative.
- **Linked content**:
  - `[added]` Rosenblatt, [The perceptron: a probabilistic model for information storage and organization in the brain](https://psycnet.apa.org/record/1959-09865-001) (1958)
  - `[added]` [Perceptron](https://en.wikipedia.org/wiki/Perceptron), Wikipedia: Mark I Perceptron, the 1969 critique
- **TODO**: `[verify]` the 400 photocells.

---

## 11. Deep Blue

- **Section**: Timeline
- **Timeline**: deepblue
- **Title**: Deep Blue beat Kasparov with search and hand-written rules
- **Narrative**:
  - 1997: IBM's Deep Blue beats world chess champion Garry Kasparov, the first time a computer wins a match against a reigning world champion under tournament conditions. A year earlier, in 1996, Kasparov had still won 4-2.
  - Search: Deep Blue looked at about 200 million positions per second, usually six to eight moves ahead and in critical lines twenty or more.
  - Rules written by people: to judge a position it used an evaluation function with thousands of features, such as material, king safety and pawn structure, tuned together with chess grandmasters. An opening book and endgame databases covered the start and the end of the game.
  - Special hardware: 30 processors and 480 custom chess chips in an IBM supercomputer, built for this one job.
  - It did not learn the game: every rule came from people. It could only play chess. This is symbolic AI at its peak, and the limit is clear: the world has too many cases to write a rule for each one.
- **Visual**: Left, the photo of Kasparov at the board in the 1997 rematch (`img/kasparov-deep-blue.jpg`, from Britannica), with below it a small photo of the Deep Blue machine (`img/deep-blue.jpg`, James the photographer, CC BY 2.0) and the caption "Kasparov in the 1997 rematch. Deep Blue (small photo), IBM's chess computer, lost to him in 1996 (2-4) and won in 1997 (3.5-2.5)." Right, four cards stacked, each on its own click: "It searched" (about 200 million positions per second, usually 6 to 8 moves ahead, in critical lines 20 or more); "It followed rules written by people" (an evaluation function with thousands of features tuned with grandmasters, plus an opening book and endgame databases); "It ran on special hardware" (30 processors and 480 custom chess chips); a navy card "It did not learn the game and could only play chess." No hype curve and no AI winters on this slide.
- **Linked content**:
  - `[added]` [IBM: Deep Blue](https://www.ibm.com/history/deep-blue)
  - `[added]` [Deep Blue](https://en.wikipedia.org/wiki/Deep_Blue_(chess_computer)), Wikipedia
  - Image: [Deep Blue](https://commons.wikimedia.org/wiki/File:Deep_Blue.jpg) (James the photographer, CC BY 2.0)
  - Image: Kasparov vs Deep Blue, [Britannica](https://www.britannica.com/topic/Deep-Blue)
- **TODO**: `[verify]` the usage rights of the Britannica photo before sharing the deck outside Dataminded. `[verify]` the figures on search depth, the number of evaluation features, the processors and chess chips, and the match scores.

---

## 12. What enabled machine learning

- **Section**: History
- **Timeline**: boom
- **Title**: The deep learning revolution
- **Narrative**:
  - Most ideas behind neural networks are decades old. They only became practical when three things came together.
  - Compute: GPUs were built for video games, a huge consumer market that kept them cheap. They turned out to be ideal for the parallel maths in neural networks, and Nvidia's CUDA (2007) made them programmable for general computing. GPU compute per dollar doubled roughly every 2.5 years between 2006 and 2021 (Epoch AI). In 2012 AlexNet was trained in five to six days on two Nvidia GTX 580 gaming GPUs.
  - Data: digitisation produced data at a scale never seen before. IDC estimates about 2 zettabytes of data were created worldwide in 2010 and about 64 zettabytes in 2020. Crowdsourcing made labelling affordable: on Amazon Mechanical Turk (launched 2005), about 49,000 workers in 167 countries labelled the 14 million images of ImageNet between 2008 and 2010.
  - Algorithms and tooling: deep networks were hard to train because the signal faded on its way through many layers. Better starting weights (Glorot and Bengio, 2010) and the combination of careful initialisation and momentum (Sutskever, Martens, Dahl and Hinton, ICML 2013) made deep networks trainable, together with ReLU activations and dropout. AlexNet won the 2012 ImageNet competition with a top-5 error of 15.3%, against 26.2% for the runner-up. Google open-sourced TensorFlow in 2015 and Meta released PyTorch in 2016: everyone could build on top of the same tools and published models.
  - The graph (after Andrew Ng): traditional algorithms (logistic regression, SVMs) improve with more data and then level off. Neural networks keep improving, and the bigger the network, the more data it can use. That is why the three ingredients together mattered: big networks need big compute and big data. The graph is a conceptual sketch, not measured data.
- **Visual**: Title "The deep learning revolution". Three-column grid of five cards, no source line.
  - Cards: 1. Massive datasets (ImageNet chip), 2. GPU acceleration (NVIDIA CUDA logo), 3. Algorithmic refinements (chips ReLU, Dropout, ResNet, GAN, Transformer), 4. Open-source frameworks (TensorFlow and PyTorch logos), 5. Corporate capital (DeepMind logo).
  - The callout "The tipping point: AlexNet, 2012" (26% to 15.3% top-5 error) was removed from the slide; it stays in the narrative.
  - The Andrew Ng performance graph was dropped from this slide.
  - `[verify]` Logos from Wikimedia Commons (CUDA, TensorFlow, PyTorch, DeepMind): check trademark use before the deck leaves Dataminded.
- **Linked content**:
  - `[added]` [Trends in GPU price-performance](https://epoch.ai/blog/trends-in-gpu-price-performance), Epoch AI: FLOP/s per dollar doubles every ~2.5 years (470 GPUs, 2006-2021)
  - `[added]` [Deep Learning in Neural Networks: An Overview](https://arxiv.org/abs/1404.7828) (Schmidhuber, 2014): gaming as the market that drove GPU prices down
  - `[added]` [IDC Global DataSphere](https://www.red-gate.com/blog/database-development/whats-the-real-story-behind-the-explosive-growth-of-data), secondary coverage: ~2 ZB (2010) to 64.2 ZB (2020)
  - `[added]` [ImageNet](https://en.wikipedia.org/wiki/ImageNet), Wikipedia: Mechanical Turk, ~49,000 workers in 167 countries
  - `[added]` Glorot and Bengio, [Understanding the difficulty of training deep feedforward neural networks](https://proceedings.mlr.press/v9/glorot10a.html) (AISTATS 2010)
  - `[added]` Sutskever, Martens, Dahl, Hinton, [On the importance of initialization and momentum in deep learning](https://proceedings.mlr.press/v28/sutskever13.html) (ICML 2013)
  - `[added]` [AlexNet](https://en.wikipedia.org/wiki/AlexNet), Wikipedia
  - `[added]` [Why is deep learning taking off?](https://www.deeplearning.ai/), Andrew Ng, DeepLearning.AI
- **TODO**: `[verify]` the IDC figures: some IDC editions give 1.2 ZB for 2010 and 59 ZB for 2020.

---

## 13. What is machine learning?

- **Section**: History
- **Timeline**: boom
- **Title**: Deterministic logic vs machine learning
- **Narrative**:
  - Example: predict who survived the Titanic. The classic Kaggle dataset has 891 passengers with class, sex, age, fare and whether they survived. 38% survived.
  - Exact logic: a developer studies the problem and writes the rules. "Women and children first, and the higher classes got to the lifeboats first." Evaluate, analyse the errors, write more rules. The program becomes a long list of rules that is hard to maintain, and it only answers yes or no.
  - The data shows why rules are hard: 74% of women survived and 19% of men; 63% in first class, 47% in second, 24% in third. Many third-class women died, some first-class men survived. Every exception needs a new rule.
  - Machine learning flips this: give the algorithm the data and the answers (who survived), and it learns the rules itself. The result is a model that gives a probability: a 17-year-old woman in first class gets a high chance of survival, a 20-year-old man in third class a low one.
  - When the data changes, retrain the model instead of rewriting the rules.
  - The trade-off: a model is probabilistic. It is right most of the time, never all of the time, and it is harder to explain why it made a decision.
  - The schematics are redrawn in the deck's own style after GeeksforGeeks (Traditional Programming vs Machine Learning).
- **Visual**: A black and white photo of the Titanic (`img/titanic-1912.jpg`, F.G.O. Stuart 1912, public domain) level with the title, left of the key concept callout so they do not overlap. Two full-width cards stacked: exact logic on top, machine learning at the bottom. Click order: 1 the top card with its text, 2 its schema, 3 the bottom card with the table, 4 the inputs → model → output schema, 5 the Input/Model/Output and training schema. Each card has the explanation on the left and the schema on the right, drawn in HTML/CSS in the deck's schema style.
  - Top card "Exact logic: a human writes the rules": left the Python rule and "Every exception needs a new rule."; right Input → Program → Output.
  - Bottom card "Machine learning: the algorithm learns from examples": left the Titanic table (two example passengers) and, below it, a small schema: three input chips ("female (0 or 1)", "age", "fare") → a Model box with the brain icon → "survived (0 or 1)", kept close together. Right: Input → Model → Output, and below it Data → Training → Model (labelled "trained"), the Model box with a purple outline.
  - `[verify]` The diagrams are redrawn after GeeksforGeeks (Traditional Programming vs Machine Learning).
- **Linked content**:
  - `[added]` [Kaggle: Titanic, machine learning from disaster](https://www.kaggle.com/c/titanic)
  - `[added]` [RMS Titanic leaving Southampton, 1912](https://commons.wikimedia.org/wiki/File:RMS_Titanic_3.jpg), Wikimedia Commons, public domain: photo on the slide
  - `[added]` [How likely was one to survive on the Titanic?](https://hackernoon.com/how-likely-was-one-to-survive-on-the-titanic), HackerNoon: survival rates by sex and class
  - `[added]` [Traditional Programming vs Machine Learning](https://www.geeksforgeeks.org/machine-learning/traditional-programming-vs-machine-learning/), GeeksforGeeks: source of the two diagrams
  - Aurélien Géron, Hands-On Machine Learning (O'Reilly), figures 1-1 "The traditional approach" and 1-2 "Machine learning approach" (source images in `../images/traditional approach.png` and `../images/machine learning.png`). Also figure 1-3: the model adapts automatically when the data changes.

---

## 14. A neural network

- **Section**: History
- **Timeline**: boom
- **Title**: A neural network is many perceptrons in layers
- **Narrative**:
  - The model box from the previous slide, opened up. Same Titanic passenger: female, age and fare go in, a chance of survival comes out.
  - Every circle is one neuron, and each neuron is the perceptron from 1958: inputs times weights, summed, then an activation function (sigmoid on the slide, ReLU in most hidden layers today).
  - One perceptron draws one straight line (no XOR). Layers of them, each feeding the next, learn far more complex patterns.
  - Training: compare the output with the real answer and nudge every weight a little (backpropagation, 1986). Repeat for thousands of examples.
  - At scale: many layers, millions to billions of weights. From here on a brain icon stands for such a network.
- **Visual**: SVG network: three inputs (female, age, fare) → hidden layer → output "survived 0.87". Click 1 zooms into one neuron (w1, w2, w3 → Σ → sigmoid). Click 2 swaps in the deep version ("the same perceptrons, many layers: millions to billions of weights") collapsing into a Model box. Three numbered callouts: Layers, Training, Deep learning. Key concept: Neural network.

---

## 15. Machine learning solves new problems

- **Section**: History
- **Timeline**: boom
- **Title**: New possibilities
- **Narrative**:
  - Some problems can't be solved with exact logic at all. Try telling a cat from a dog in a photo.
  - To a computer a photo is a grid of numbers. This cat photo is 674 × 900 pixels, each with a red, green and blue value between 0 and 255: about 1.8 million numbers. The grid on the slide shows a few grey values from the cat's face.
  - A rule would have to say something like "if pixel (180, 300) is darker than 50 and pixel (186, 306) is brighter than 90, it's a cat". Move the cat ten pixels, change the light, the angle or the breed, and every pixel changes. Nobody can write these rules.
  - Machine learning learns them instead. A convolutional neural network (CNN) looks at small patches of pixels. The first layers learn to detect edges, the next layers combine them into shapes such as ears, eyes and whiskers. Pooling shrinks the picture while keeping what matters. A final neural network turns those features into a probability per class: for example 92% cat, 8% dog.
  - It learns all of this from thousands of labelled photos. Nobody tells it what an ear looks like. The same approach works for speech, handwriting and translation.
- **Visual**: Everything appears step by step: first the cat and dog photos, then the pixel grid, then the struck-through rule, then the CNN schema with its caption. Top row, three columns:
  - The cat photo (`img/cat.jpg`) and dog photo (`img/dog.jpg`) side by side.
  - "What the computer sees": a 5 × 6 grid of real grey values (0-255) from the cat's face, each cell shaded by its value, with the caption "674 × 900 pixels × 3 colours = 1.8 million numbers".
  - A card with the pixel rule struck through: `if pixel[180, 300] < 50 and pixel[186, 306] > 90: animal = "cat"`, and below it "Move the cat ten pixels or change the light, and the rule breaks."
  - Bottom, full width: the jonnified CNN schema (`img/cnn-cat-dog.png`: pixels → convolution (edges, ears, whiskers) → pooling → neural network with two output nodes → cat / dog), with the caption "Machine learning: the network learns which pixel patterns mean cat or dog from thousands of labelled photos".
- **Linked content**:
  - `[added]` [Machine learning: introduction to convolutional neural networks](https://www.slideshare.net/slideshow/machine-learning-introduction-to-convolutional-neural-networks/80181738), SlideShare: the schema from image input through convolution, pooling and a neural network to cat/dog outputs
  - Images: [cat](https://commons.wikimedia.org/wiki/File:Cat_November_2010-1a.jpg) (Alvesgaspar, CC BY-SA 3.0), [dog](https://commons.wikimedia.org/wiki/File:YellowLabradorLooking_new.jpg) (CC BY-SA 3.0)
  - The CNN schema was drawn for this deck and redrawn in Jonny's style with the jonnify skill (Gemini 2.5 Flash Image on Vertex AI). The "Dog" label was retouched by hand after the model misspelled it.

---

## 16. Reinforcement learning and AlphaGo

- **Section**: Timeline
- **Timeline**: boom
- **Title**: AlphaGo taught itself Go and beat the world champion
- **Narrative**:
  - Deep learning needs labelled examples. Many problems have none: nobody can label the best move in Go. Reinforcement learning (RL) works without labels. An agent acts in an environment, gets a reward when it does well and learns by trial and error which actions pay off.
  - Go is the test case. It has more possible positions than atoms in the universe, so the search with expert rules that won chess in 1997 cannot work.
  - DeepMind's AlphaGo first learned from human games, then played millions of games against itself and improved from the results. In March 2016 it beat Lee Sedol, one of the best players ever, 4-1. In game 2 it played move 37, a move no human would play and that experts first took for a mistake.
  - Why it matters here: reinforcement learning was applied to train LLMs, and it returns twice in this story. ChatGPT is tuned with human feedback (RLHF), and reasoning models learn to think with RL on problems that have a checkable answer.
- **Visual**: On entry only the photo of the match (AlphaGo vs Lee Sedol, DeepMind) with caption, large in the middle of the slide. Click 1: the photo slides to its place top right, and on the left, drawn in HTML/CSS in the schema style, "Board state" → Agent (AlphaGo, robot icon) → "Next move" appears. Click 2: the agent box becomes Model (brain icon) and the reinforcement learning (training) loop appears around it: the move goes to the Environment (the Go game), which returns the new board and the reward (win or loss) to the model. Click 3: three cards appear under the photo: Deep Blue 1997, AlphaGo 2016 (with the Move 37 note) and LLMs 2022 and later: "Reinforcement learning was applied to train LLMs: human feedback for ChatGPT, checkable answers for reasoning models."
- **Linked content**:
  - `[added]` Silver et al., [Mastering the game of Go with deep neural networks and tree search](https://www.nature.com/articles/nature16961) (Nature, 2016)
  - `[added]` [AlphaGo, the movie](https://www.youtube.com/watch?v=WXuK6gekU1Y) (DeepMind, free on YouTube)
  - Photo: [Popular Mechanics](https://www.popularmechanics.com/technology/a19844/googles-alphago-ai-wins-first-round-against-go-champion/) (DeepMind)
- **TODO**: `[verify]` the usage rights of the match photo (DeepMind broadcast still, via Popular Mechanics) before sharing the deck outside Dataminded. The group will share links on reinforcement learning and AlphaGo. `[verify]` the claim about atoms in the universe (about 10^170 positions against about 10^80 atoms).

---

## 17. How AI reads text

- **Section**: Timeline
- **Timeline**: boom
- **Title**: How AI reads text: from words to numbers
- **Narrative**:
  - A network cannot read letters, only numbers. So text goes through two steps before any model sees it.
  - Step 1, tokens: the text is split into tokens. A token is a piece of text, and that is not always a word. Common words such as "the" or "cat" are one token, rare or long words are split into pieces. In English a token is about three quarters of a word, so 1,000 tokens is roughly 750 words. Every token has a fixed ID in the model's vocabulary of about 200,000 tokens. Models, prices and context windows all count tokens, not words. The IDs on the slide are real (OpenAI o200k tokenizer).
  - Step 2, embeddings: each token ID is looked up in a table and replaced by a vector, a list of hundreds or thousands of numbers. Every token gets its own vector, also the pieces "Data" and "minded". The numbers on the slide are illustrative.
  - Step 3, meaning becomes position: the numbers are chosen so that tokens with a similar meaning get similar vectors. Picture the vectors as points on a map: "teaches", "explains" and "trains" sit close together, "AI" and "machine learning" sit in another corner, and "banana" is far from all of them. The map is a conceptual 2D sketch.
  - Where do the numbers come from? From training. word2vec, from Google in 2013 (Mikolov and colleagues), learns them by reading lots of text: words used in similar contexts get similar numbers. The famous example: take the numbers of "king", subtract those of "man" and add those of "woman", and the closest word is "queen". Meaning becomes something a computer can calculate with.
  - These embeddings are the input of every model that follows: the RNN on the next slide, the transformer and today's LLMs.
- **Visual**: Three cards in a row, each on its own click, then a navy band, all with short text only (the explanations are in the speaker notes). Card 1 "Tokens": the sentence as words on top ("Dataminded", "teaches", "AI"), an arrow "split into tokens", and below it the tokens "Data" and "minded" (the two pieces of "Dataminded", in purple), "teaches" and "AI", without token numbers, then the line "A token is a piece of text, not always a word." The split is simplified for the slide (a real tokenizer cuts "Dataminded" into "Dat" + "am" + "inded"). Card 2 "Embeddings": four example vectors, one per token (Data, minded, teaches, AI; illustrative numbers) and "Each token becomes a list of numbers." Card 3 "Meaning becomes position": the 2D map (teaches, explains, trains close together; AI and machine learning in another cluster; banana far away) and "Similar meaning, similar numbers." Navy band: "The numbers come from training (word2vec, 2013): king − man + woman ≈ queen".
- **Linked content**:
  - `[added]` Mikolov et al., [Linguistic Regularities in Continuous Space Word Representations](https://aclanthology.org/N13-1090.pdf) (2013)
  - `[added]` [OpenAI Tokenizer](https://platform.openai.com/tokenizer): try tokenizing text live

---

## 18. The problem with recurrent networks

- **Section**: Timeline
- **Timeline**: boom
- **Title**: RNNs read word by word, so they forget and train slowly
- **Narrative**:
  - Text is a sequence: the meaning of a word depends on words around it, sometimes far away. Take "The cat sat on the sofa". To know who sat on the sofa, the model must still know "cat", four words earlier. In real texts the distance is often much larger.
  - The previous slide showed how text becomes numbers: every word, or piece of a word, is an embedding vector. The question now is how a network reads a whole sequence of them.
  - Before 2017 the standard tool is the recurrent neural network (RNN). It reads like we read aloud: one word at a time. At each step it takes the next word plus a memory of everything so far, updates the memory and passes it on.
  - Problem 1, it forgets. The memory is one fixed-size list of numbers that is overwritten at every step. Every new word pushes out a bit of the old ones, so by the time the network reaches "are", "keys" is faint. The longer the sentence, the worse it gets.
  - Problem 2, it is slow. Step 5 needs the memory of step 4, so the steps cannot run at the same time. A 16-word sentence is 16 steps one after the other, and GPUs, built to do thousands of things at once, sit idle.
  - 2014: Bahdanau and colleagues add attention: when producing a word, the model looks back at all input words and weighs them. It helps with forgetting, but the network still reads word by word.
- **Visual**: One diagram with one example sentence, "The cat sat on the sofa",, without a caption. Six cells in a row, each a box with the brain icon (no text), connected by arrows (the memory). Under each cell the input word (The, cat, sat, on, the, sofa) in a box, above each cell the predicted next word in purple (cat, sat, on, the, sofa, "."), joined to the cell by arrows. No text cards at the top. Click 1: under the cells a row of bars that shrink from full at "cat" to almost nothing at "sofa", labelled "how much of "cat" is still remembered when the network reaches each word". Click 2: two cards: 1 "It forgets. The memory fades with every step, so "cat" is almost gone at the end." and 2 "It is slow. 6 words, 6 steps one after the other. GPUs sit idle."
- **Linked content**:
  - `[added]` Bahdanau, Cho, Bengio, [Neural Machine Translation by Jointly Learning to Align and Translate](https://arxiv.org/abs/1409.0473) (2014)
  - `[added]` [Understanding LSTM Networks](http://colah.github.io/posts/2015-08-Understanding-LSTMs/), Christopher Olah (2015): the LSTM idea (cells with gates and a memory line) is based on this

---

## 19. Attention is all you need

- **Section**: Timeline
- **Timeline**: transformer
- **Title**: The transformer lets every word look at every other word
- **Narrative**:
  - 2017: eight researchers at Google publish "Attention Is All You Need" (12 June 2017). The transformer drops the recurrence completely.
  - Self-attention answers problem 1: every word looks at every other word directly, so "sofa" connects straight to "cat", however far apart they are. Positional encodings keep track of word order.
  - It also answers problem 2: all words are processed at the same time, so training runs in parallel on GPUs. The big model trained in about 3.5 days on 8 Nvidia P100 GPUs and beat the state of the art in English-German and English-French translation.
  - More GPUs and more data now simply give a better model. That is the door to scaling.
  - The "T" in GPT stands for transformer. Every major LLM today is built on it, and the paper has over 250,000 citations. The next slide opens the box of such an LLM.
- **Visual**: The same example sentence as on the previous slide, "The cat sat on the sofa", in the same style. Top, very high level: the input words in boxes along the bottom, one wide box with the brain icon above them (the transformer: all words go in at once, in parallel), and above it the predicted next words in purple (cat, sat, on, the, sofa, "."), joined by arrows. Click 1: below the input words, arcs from "sofa" to the other words, thick for "cat", thinner for "sat" and the rest, with the caption "Every word looks at every other word directly: "sofa" pays most attention to "cat"". Click 2: two compact cards, each with a round icon: "It remembers. "sofa" connects straight to "cat", however far apart they are." and "It is fast. All words at once, trained in parallel on GPUs (3.5 days on 8 GPUs)."
- **Linked content**:
  - `[added]` [Attention Is All You Need](https://en.wikipedia.org/wiki/Attention_Is_All_You_Need), Wikipedia
  - Vaswani et al., [Attention is all you need](https://arxiv.org/abs/1706.03762) (2017)
  - The full transformer architecture diagram: [Wikimedia Commons](https://commons.wikimedia.org/wiki/File:The-Transformer-model-architecture.png) (Yuening Jia, CC BY-SA 3.0), file kept as `img/transformer-architecture.png`.

---

## 20. LLMs are neural networks

- **Section**: The LLM
- **Timeline**: transformer
- **Title**: From transformer to large language model
- **Narrative**:
  - The transformer is the engine, but an LLM is more than the engine. This slide shows the whole path from text to the next token.
  - A neural network only works with numbers, so the text goes through a few steps before the model can predict anything.
  - Tokens: the text is split into tokens, pieces of words. "The cat sat on a" becomes five tokens, each with a fixed ID from the model's vocabulary of about 200,000 tokens. Common words are one token, rare words are split into several pieces. In English a token is about three quarters of a word.
  - Embeddings: each token ID is looked up in a table and replaced by a vector, a list of thousands of numbers. Tokens with a similar meaning get similar vectors: "cat" sits close to "dog" and far from "spreadsheet". These vectors are learned during training.
  - Neural network: the transformer mixes the vectors with attention, so each token carries its context ("bank" next to "river" or next to "account"). The network itself is nothing more than billions of numbers, the parameters. Together they fit in one file.
  - Output: for every token in the vocabulary, the model gives a probability that it comes next. "sofa" is the most likely, but "floor", "chair" and "bed" also get a share.
  - The model picks one token, usually one of the most likely ones (the temperature decides how adventurous it is), adds it to the text and starts again. A whole answer is generated token by token.
  - The token IDs are real (OpenAI's o200k tokenizer). The vector values and the probabilities are illustrative.
- **Visual**: No source line. The blocks appear one after the other: tokens, embeddings, the neural network, the next-token probabilities, and last the loop arrow with its note. One schematic drawing (inline SVG), left to right:
  - Tokens: five chips stacked vertically, `The` ` cat` ` sat` ` on` ` a`, each with its ID (976, 9059, 10139, 402, 261). Header "Tokens", subtitle "The cat sat on a".
  - Embeddings: an arrow from each token to a row of shaded squares (a vector), with "…". Header "Embeddings", subtitle "a vector per token".
  - Neural network (transformer): an input node per embedding, two hidden layers and an output layer, all connected. Header "Neural network (transformer)", subtitle "billions of parameters".
  - Next token: an arrow from each output node to a horizontal probability bar: sofa 41%, floor 18%, chair 12%, bed 9%, table 7%, other 13%. "sofa" and its output node highlighted in purple.
  - A dashed purple loop from the probabilities back to the tokens: "add “sofa” to the text and predict the next token".
- **Linked content**:
  - [PXL deck "Agentic AI in Production", slide 12](https://docs.google.com/presentation/d/16OnOb5z-AYa88YFkt09z9he3psj45-l61xJ3wVDB-AA/edit?slide=id.g3db9eacba3a_0_513#slide=id.g3db9eacba3a_0_513)
  - `[added]` [OpenAI Tokenizer](https://platform.openai.com/tokenizer): try tokenizing text live
  - `[added]` [Intro to Large Language Models](https://www.youtube.com/watch?v=zjkBMFhNj_g) (Andrej Karpathy)

---

## 21. How an LLM is trained: three steps

- **Section**: The LLM
- **Timeline**: transformer
- **Title**: Training an LLM in 3 steps
- **Narrative**:
  - The recipe is the one OpenAI described for InstructGPT in 2022, and the basis for ChatGPT. Each step fixes a problem of the step before.
  - Step 1, pre-training: hide the next word of a text, let the model guess it, and nudge its parameters when it is wrong, like the perceptron nudged its weights. The text is its own label, so nobody has to annotate anything. For Llama 2 70B: about 10TB of text. One book is roughly 1MB of plain text, so that is on the order of 10 million books. 6,000 GPUs for 12 days, about $2M. The problem: the base model only continues text. Ask it what the capital of France is and it may continue with more quiz questions. It also repeats toxic and false text from the internet.
  - Step 2, supervised fine-tuning (SFT): fixes the first problem by showing what a good answer looks like. People write ideal answers to example prompts and the model is trained on these pairs. Who does that? For InstructGPT, contractors selected and trained for the job wrote the examples; today companies hire annotators and domain experts, often through data vendors. The problem: good answers are slow and expensive to write, so there are few, and the model only imitates them. It has no sense of better or worse.
  - Step 3, RLHF: fixes the second problem. Ranking is easier than writing, so people can judge far more answers. The model writes several answers, people rank them, a reward model learns their taste and scores far more answers than people could. The model is trained with reinforcement learning (the AlphaGo idea, with the reward model as the score) to write answers people prefer. InstructGPT used about 33,000 ranked prompts. A small model after these steps was preferred over a 100 times larger one without them.
  - Steps 2 and 3 are cheap compared to step 1: days on a few GPUs instead of months on thousands. This is how GPT-3 became ChatGPT.
- **Visual**: Source line: Ouyang et al., InstructGPT (2022). Three cards in a row, one per click, with a number badge, a step name and an arrow between them. Each card has the same rows: "Learns from", "Problem" (coral; card 3 has "Result" in green instead) and an example answer to "What is the capital of France?". 1 Pre-training: a chunk of the internet, ~10TB of text, about 10 million books / problem: continues text instead of answering, copies toxic or false web text / example: more quiz questions. 2 Supervised fine-tuning: ideal answers written by human contractors / problem: costly to write, so few; it only imitates / example: "Paris." 3 RLHF: people ranking its answers, a reward model learns their taste / result: a helpful, honest and polite assistant / example: "Paris, the capital of France. Want to know more about the city?". Below, a navy band: "~99% of the compute goes into step 1 (Llama 2 70B: 6,000 GPUs, 12 days, ~$2M). Steps 2 and 3 take days."
- **Linked content**:
  - [Training language models to follow instructions with human feedback](https://arxiv.org/abs/2203.02155) (Ouyang et al., InstructGPT, 2022)
  - [Intro to Large Language Models](https://www.youtube.com/watch?v=zjkBMFhNj_g) (Andrej Karpathy)
  - [State of GPT](https://www.youtube.com/watch?v=bZQun8Y4L2A) (Andrej Karpathy, 2023)
- **TODO**: `[verify]` the figures: 33k reward model prompts and "1.3B beat 175B" are from the InstructGPT paper; "about 99% of the compute" is from notes on Karpathy's State of GPT; the Llama 2 70B numbers are from Karpathy's intro talk; the 10 million books is our own estimate at about 1MB of text per book.

---

## 22. The limits of a trained LLM

- **Section**: The LLM
- **Timeline**: transformer
- **Title**: An LLM has limits
- **Narrative**:
  - Training gives a capable assistant, with three limits that matter at work.
  - Limited attention: the longer the input, the worse the answers, even when the right information is in there (13.9% to 85% drop as context grows, Du et al.).
  - Frozen training data: the weights stop changing at the cut-off. Anything later does not exist for the model.
  - Only generic data: public internet, books and code, never your sales, contracts or tickets, so it may make up an answer.
  - Retraining for every fact or company is too expensive. The fix comes from the context we send: tools, retrieval and context engineering.
- **Visual**: Three cards: Limited attention (chart after Du et al.), Frozen training data (timeline with the cut-off: "the model stops learning here" vs today), Only generic data (public internet, books, code vs your sales, contracts, tickets).
- **Linked content**: `[verify]` Du et al., arXiv:2510.05381, source of the chart

---

## 23. The service that shook the world

- **Section**: History
- **Timeline**: chatgpt
- **Title**: The new kid on the block
- **Narrative**:
  - On 30 November 2022 OpenAI released ChatGPT: the same kind of model, fine-tuned to follow instructions and wrapped in a simple chat interface. Anyone could try it for free.
  - It reached an estimated 100 million users in two months. For comparison, TikTok took about nine months and Instagram about two and a half years. `[verify]`
  - The breakthrough was as much the interface as the model: a chat window made AI accessible to everyone.
- **Visual**: No source line and nothing from before 30 November 2022. Left, each part on its own click: a launch card with the OpenAI logo (`img/logos/openai.svg`), "ChatGPT", a pill "30 Nov 2022" and the text "The same kind of model as before, fine-tuned to follow instructions, in a simple chat window. Free for everyone."; then a white card "Time to 100 million users" with a bar per service, each with its logo (OpenAI, TikTok `img/logos/tiktok.svg`, Instagram `img/logos/instagram.svg`): ChatGPT 2 months, TikTok 9 months, Instagram 30 months, bars in proportion and all in the same purple. Last, on the right, bigger (three fifths of the width): the drawing `img/ai-labs-vs-software.jpg` (OpenAI, Anthropic and Gemini robots waving from behind a wall, while panicking software companies such as SAP, Microsoft, Google, Salesforce and AWS crowd together on the other side).
- **Linked content**:
  - `[verify]` Reuters, "ChatGPT sets record for fastest-growing user base" (February 2023), citing a UBS study
  - Drawing generated with Gemini (`images/Gemini_Generated_Image_jzaxbzjzaxbzjzax.jpg`)
- **TODO**: `[verify]` the user numbers and the comparison (Reuters / UBS).

---

## 24. A rollercoaster ride

- **Section**: History
- **Timeline**: chatgpt
- **Title**: none
- **Narrative**:
  - Since November 2022 the field has not stood still for a single month: new models, new tools, record investments, bold promises and painful setbacks follow each other at high speed.
  - Ups: every few months a new model beats the previous one, and the tasks AI can take on keep getting longer (later in this session).
  - Downs: AI-first bets that backfired, pilots without measurable return, hallucinations in the news and talk of a bubble.
  - Everyone is on the ride, whether they chose it or not. The goal of this session: understand how the ride works, so the loops are less of a surprise.
- **Visual**: No title on the slide, the photo speaks for itself. The rollercoaster photo `img/rollercoaster.jpg` (a train upside down in a corkscrew loop), large and centred.
- **Linked content**:
  - Photo: [ACE (American Coaster Enthusiasts)](https://www.aceonline.org/resource/resmgr/ace360/2022/inversions-03.jpg)
- **TODO**: `[verify]` the photo licence before sharing the deck outside Dataminded.

---

## 25. Calling an LLM

- **Section**: The LLM
- **Timeline**: chatgpt
- **Title**: Calling an LLM
- **Narrative**:
  - Behind every AI application sits an HTTP call to a model API. The format OpenAI introduced with its Chat Completions API has become the de facto standard: Mistral, DeepSeek, Google Gemini, Ollama, vLLM and most cloud platforms accept the same request. Switching models often means changing only the URL and the model name. `[verify]`
  - The model is still the same token generator: it takes the input text and predicts the next token, again and again. The parameters steer how it picks those tokens and when it stops.
  - Walk through the request:
    - model: which model generates. Bigger models are smarter, smaller ones faster and cheaper.
    - messages: the input text, the prompt.
    - temperature: how much randomness goes into picking the next token. 0 almost always picks the most likely token, which suits facts and extraction. Higher values give more varied, creative text.
    - max_completion_tokens: the maximum number of tokens to generate, a cap on cost and latency. For reasoning models the cap includes the thinking tokens.
    - stop: text that ends the generation as soon as it appears, for example a newline.
    - n: generate several answers for the same input, for example three slogans to choose from.
    - stream: send the tokens as soon as they are generated, so the user sees the answer appear.
  - The response holds the generated text, a finish_reason (stop when the model ended by itself, length when it hit max_completion_tokens) and the usage: how many tokens went in and came out. That usage is the bill, see the costs on the access slide.
- **Visual**: No source line. Two rows on their own click, in the layout of the chatbot slide: Sofie's message (user bubble, `avatars/person-6.png`) → the request, then the chatbot's answer (bubble) ← the response. Both as syntax-highlighted JSON code blocks (OpenAI Chat Completions format), plain, without highlighting: the request asks for a one-line slogan for a bakery, with `model`, `messages`, `temperature`, `max_completion_tokens`, `stop`, `n` and `stream`; the response holds the generated text, `finish_reason` and `usage`. No parameter table: the parameters are explained in the narrative.
- **Linked content**:
  - `[added]` [OpenAI Chat Completions API reference](https://platform.openai.com/docs/api-reference/chat/create)
  - `[added]` [OpenAI compatibility in the Gemini API](https://ai.google.dev/gemini-api/docs/openai), example of another provider accepting the same format

---

## 26. Chatbot: an LLM in a loop

- **Section**: From LLM to agent
- **Timeline**: chatgpt
- **Title**: From LLM to chatbot
- **Narrative**:
  - The model has no memory. Every API call stands on its own (see calling an LLM). A chatbot creates the illusion of a conversation by keeping the history itself and sending all of it with every new question.
  - Turn 1: Sofie asks what a data product is. The application sends one request with two messages: the system prompt with the instructions and her question. The response is one assistant message. The model can answer this from what it learned in pre-training.
  - Turn 2: she asks "Give an example for a webshop." On its own that question means nothing: an example of what? So the application sends the system prompt, her first question, the first answer and the new question. Only the last message is new; the rest is resent.
  - Watch the prompt tokens: 18 in the first call, 47 in the second. Every turn the list gets longer, so long conversations get slower and more expensive (input tokens, see the costs slide), and when the list no longer fits in the context window (the maximum amount of text the model can read in one call) the chatbot starts to forget the start of the conversation.
  - This works because the question only needs general knowledge. As soon as Sofie asks about her own company's data, such as last quarter's revenue, the model cannot know the answer. That needs tools, the next slides.
  - The token counts and the answers are illustrative.
  - Last click: Sofie never talks to the model directly. Between her and the LLM API sits the application. It keeps the history, builds the request with all messages and calls the model. That is the part we are building in this session.
- **Visual**: A simple conversation that the model can answer from its own knowledge (user Sofie, avatar `avatars/person-6.png`) as four rows stacked under each other, each on its own click: a short chat bubble on the left (Sofie: "What is a data product?" / chatbot: "A dataset with a clear owner." / Sofie: "Give an example." / chatbot: "An orders table, owned by sales.") and, at the same time, the matching API request (→) or response (←) on the right, as syntax-highlighted JSON code blocks in the format of the calling-an-llm slide, with only the new part highlighted and the resent history dimmed. Only `model` and `messages`. The `usage` prompt tokens are 18 in the first and 47 in the second response. Last click: Sofie ⇄ The application (keeps the history, builds the request) ⇄ LLM API (stateless).


---

## 27. The building blocks of a chatbot

- **Section**: From LLM to agent
- **Timeline**: chatgpt
- **Title**: Components of a chatbot
- **Narrative**:
  - Every AI application has the same three building blocks. The entry point is where the user asks the question: a chat window, a Slack bot, a button in a product or an API. The LLM is the model behind an API, and it is stateless (see calling an LLM). In between sits the orchestration: the application code that receives the question, builds the message list, calls the model and passes the answer back.
  - The orchestration is also where the conversation lives. As on the previous slide, the context grows every turn: the system prompt, every question and every answer. After turn 3 the list already holds six messages, and all of them go to the LLM again with the next question.
  - After every turn the orchestration stores that message list in memory, for example a database, with one record per session. That stored context is the memory of the conversation.
  - The context window is the maximum number of tokens a model can handle in one call: instructions, the whole conversation and the answer together. Every turn adds to the context, so a long conversation eventually no longer fits.
  - When the context grows past the context window, the orchestration has to trim it or summarise the oldest turns. This is short-term memory for one session. The model itself never remembered anything: a session can be resumed later only because the orchestration loads the stored messages and sends them again.
  - This one cannot act yet; tools come on the next two slides.
  - The next slides add the other building blocks of the schema: tools and internal knowledge.
- **Visual**: No source line. The parts appear one after the other: first the entrypoint, then the orchestration with the memory, then the LLM, and last the card "The context grows every turn". The context window itself is explained in the speaker notes and named in the key concept callout. Two columns.
  - Left: the schema as boxes with a thick outline, each with a Phosphor icon in purple and its name below, in the same style as the other schemas (Entrypoint: chat bubble, Orchestration: flow arrow, Memory: database, LLM: brain; the LLM box has a purple outline). Arrows: Entrypoint ⇄ Orchestration ("question", "answer"), Orchestration ⇄ LLM ("full context", "answer"), and below the orchestration Orchestration ⇄ Memory ("store", "load").
  - Right: a panel "The context grows every turn" with three stacks of message chips (system, user, assistant) for turn 1 (2 messages), turn 2 (4) and turn 3 (6), and the line "After every turn the orchestration stores the full list in memory, one record per session." Below, a second panel in the same style, with an icon: "The context window: the maximum number of tokens an LLM can handle in one call. When the context grows past it, the orchestration trims or summarises the oldest turns."
- **Linked content**:
  - [PXL deck "Agentic AI in Production", "Enterprise Agentic AI is more than just the LLM"](https://docs.google.com/presentation/d/16OnOb5z-AYa88YFkt09z9he3psj45-l61xJ3wVDB-AA/edit?slide=id.g3dbd90609e5_1_16#slide=id.g3dbd90609e5_1_16): the full schema with internal knowledge, memory and monitoring

---

## 28. Why agentic

- **Section**: From LLM to agent
- **Timeline**: chatgpt
- **Title**: A bare LLM cannot see your data
- **Narrative**:
  - The chatbot from the previous slide. Sofie asks for net revenue per region last quarter; it can't answer, or worse, makes up a number.
  - The answer sits in the sales database, but the LLM only knows its training data and the context the orchestration sends. Sofie's figures are in neither.
  - Copying the whole database into the prompt doesn't fit and is stale tomorrow. The LLM needs a way to ask for exactly the data it needs: tools, on the next slide.
- **Visual**: Chat: Sofie asks "Net revenue per region last quarter?", the chatbot answers "Sorry, I have no access to your sales data." Beside it a sales database (Benelux 4.2, France 2.4) with a question mark: "how does the LLM get this?". Below, the chatbot schema: Entrypoint → Orchestration (with Memory) → LLM. Numbers are illustrative.

---

## 29. A chatbot with a tool

- **Section**: From LLM to agent
- **Timeline**: tools
- **Title**: How to become agentic?
- **Narrative**:
  - Back to Sofie's question from the talk to your data module: net revenue per region last quarter. A bare LLM cannot know this (see the chatbot slide). With a tool it can.
  - Step 1: the harness sends her question as before, plus a list of tools the model may use. Here one tool: run_sql, with a name, a description and a JSON schema of its parameters. The model only sees this description, never the database itself.
  - Step 2: the model does not answer. It returns a tool call: run the tool run_sql with this SQL query. The finish_reason tool_calls tells the harness that it has work to do. In the real API the arguments arrive as a JSON string.
  - Step 3: the harness, not the model, runs the query on the sales database and sends a new request: the full history, the tool call and a new message with role tool that holds the result.
  - Step 4: now the model has the numbers in its context and writes the answer for Sofie. Steps 2 and 3 stay invisible to her.
  - This is the key idea of tools: the model only decides which tool to call with which input. The harness executes it, and decides what is allowed: a read-only user, only certain tables, approval before anything is changed.
  - The numbers and the query are illustrative.
- **Visual**: No source line. Four rows stacked under each other, each on its own click, in the same layout as the chatbot slide: a short step on the left (Sofie: "Net revenue per region last quarter?"; LLM, not shown to Sofie: "Asks to run run_sql"; Harness, not shown to Sofie: "Runs the query"; chatbot: "Benelux €4.2M, France €2.4M.") and the matching API request (→) or response (←) on the right, as syntax-highlighted JSON code blocks in the format of the calling-an-llm slide, with the relevant part highlighted (the tool definition, the tool call, the tool result). No system message. The third request shows the context growing as on the chatbot slide: the user question, the assistant tool call and the tool result written out in full and highlighted. The tool definition has a clear description and its parameter, the tool call holds the full SQL query, and the tool result holds the returned rows. Only `model`, `tools` and `messages`.
- **Linked content**:
  - `[added]` [OpenAI function calling guide](https://platform.openai.com/docs/guides/function-calling): the tool call and tool message format
  - TTYD outline, slide 5 (Data Consumer): Sofie's question

---

## 30. Tools in the schema

- **Section**: From LLM to agent
- **Timeline**: tools
- **Title**: Harness and agent
- **Narrative**:
  - The same schema as the components slide, with one new building block on top: tools.
  - The orchestration now sends the model not only the context but also the list of available tools. The model answers with text or with a tool call. On a tool call, the orchestration runs the tool and sends the result back to the model, exactly as on the previous slide.
  - Tools are part of the harness: the harness decides which tools exist, runs them and checks what is allowed.
  - The orchestration together with its tools and memory is the harness: the code around the model. Harness plus LLM is the agent: an LLM that keeps calling tools in a loop, deciding the next step itself, until it decides the job is done. On the slide the Harness box appears on the first click, the Agent box on the second.
  - Tools give the agent eyes and hands. Eyes to get information: query a database, search the web, read files. Hands to make changes: send an email, update a record, create a ticket, run code.
  - That is what makes an agent agentic: it no longer only talks about the world, it looks things up and acts in it. The next slides show the loop this creates and how tools are connected in a standard way (MCP).
- **Visual**: No source line. Two columns.
  - Left: the schema of the components slide with the same icon boxes (entrypoint, orchestration, memory, LLM) and the new Tools box (wrench icon) on top of the orchestration. Arrows: Entrypoint ⇄ Orchestration ("question", "answer"), Tools ⇄ Orchestration ("call", "result"), Orchestration ⇄ Memory ("store", "load"), Orchestration ⇄ LLM ("context + tools", "answer or tool call"). The dashed groups "Harness" (tools, orchestration, memory) and "Agent" (harness + LLM) appear one by one: Harness on the first click, Agent on the second.
  - Right: two stacked panels, each on its own click after the Agent frame: "Eyes: get information. Query a database, search the web, read files and documents." "Hands: make changes. Send an email, update a CRM record, create a ticket, run code."
- **Linked content**:
  - [PXL deck "Agentic AI in Production", "Enterprise Agentic AI is more than just the LLM"](https://docs.google.com/presentation/d/16OnOb5z-AYa88YFkt09z9he3psj45-l61xJ3wVDB-AA/edit?slide=id.g3dbd90609e5_1_16#slide=id.g3dbd90609e5_1_16): the full schema

---

## 31. The agent loop

- **Section**: From LLM to agent
- **Timeline**: tools
- **Title**: Agentic flow
- **Narrative**:
  - Everything from the previous slides comes together in one sequence of requests and responses, shown with an example.
  - The user asks: "How many orders did we have yesterday?" The server sends the LLM a request with the context and the list of tools (harness and agent).
  - The LLM responds with a tool call, run_sql, instead of an answer. The server runs the query, gets 1284 and adds the result to the context.
  - The server sends a second request with the whole context, including the result. This time the LLM responds in text and the harness passes the answer to the user. The loop repeats until the LLM answers in text; coding agents easily run dozens of passes in one turn.
  - Every pass is a full LLM call with the whole context, so cost and time grow with every tool call. That is why harnesses limit the number of steps, summarise long contexts and ask for approval before risky tools. Around this loop sits the session: context is loaded from and stored in memory (slide 25).
- **Visual**: No source line. One sequence diagram (inline SVG) with four lifelines: User, Server, Tool, LLM. No boxes: curly braces above the lifelines group them. A purple brace "Harness" spans Server and Tool, a purple brace "Agent" spans the Harness and the LLM. Everything appears step by step (v-click): first each of the eight arrows in order, then at the end a vertical purple brace "Agent loop" on the right that spans the request, tool call, result and final response arrows (the repeating part), then the Harness brace, the Agent brace and finally a vertical purple brace "Conversational turn" on the far right that spans from the question to the answer to the user. All request and response arrows share one style (solid navy). Example: User → Server "How many orders did we have yesterday?"; Server → LLM "Request: context + tools"; LLM → Server "Response: tool call" run_sql("SELECT count(*) FROM orders …"); Server → Tool "Run the tool"; Tool → Server "Result: 1284"; Server → LLM "Request: context + tool result"; LLM → Server "Response: text" "We had 1,284 orders yesterday."; Server → User "Answer to the user".
- **Linked content**:
  - `[added]` [How tool use works](https://platform.claude.com/docs/en/agents-and-tools/tool-use/how-tool-use-works), Claude docs: the agentic loop

---

## 32. Types of tools

- **Section**: From LLM to agent
- **Timeline**: tools
- **Title**: Tool types
- **Narrative**:
  - Generic tools come with the model or the harness. Anthropic, for example, publishes bash, a text editor, web search and web fetch, among others. Some run on Anthropic's servers (web search, web fetch): the result comes back in the same response. Others run in the application (bash, text editor): Anthropic defines the schema and trains the model on it, the application executes the call.
  - Custom tools are own code: a Python function, an internal API. The tool definition is a name, a description and an input schema. Frameworks such as Pydantic AI generate that definition from the function: name, docstring and type hints. The description is what the model reads to decide when to call the tool, so it deserves the same care as a prompt.
  - Tools from vendors are built and maintained by the company behind the target system: GitHub, Atlassian, Notion, Databricks, Snowflake and hundreds more. Connect once, and the vendor keeps the tools in line with its own product.
  - Vendor tools run with the access of the connected user. Anthropic's docs warn to connect only to parties that are trusted and to review their security practices first.
- **Visual**: No source line. The three panels appear one after the other. Three panels side by side.
  - Generic tools: "Ready-made by the model provider or the harness. The model is trained to use them well." List: bash (run shell commands), text editor (read and edit files), web search (search with cited sources), web fetch (read a web page or PDF).
  - Custom tools: "Own code, described with a name, a description and an input schema." A code block with a Python function `run_sql(query)` decorated with `@tool` and a docstring.
  - Tools from vendors (building icon): "Built and maintained by the company behind the target system. Connect once; the vendor keeps the tools up to date." Logo chips (in colour): GitHub, Atlassian, Notion, Databricks, Snowflake.
- **Linked content**:
  - `[added]` [Tool use with Claude](https://platform.claude.com/docs/en/agents-and-tools/tool-use/overview): generic client and server tools
  - `[added]` [Remote MCP servers](https://platform.claude.com/docs/en/agents-and-tools/remote-mcp-servers): tools maintained by vendors
  - Logos: [Lobe Icons](https://github.com/lobehub/lobe-icons) (MIT) and [Simple Icons](https://simpleicons.org/) (CC0). The logos are trademarks of their companies.
- **TODO**: `[verify]` the list of companies that offer official tools for agents.

---

## 33. Reasoning models

- **Section**: Timeline
- **Timeline**: reasoning
- **Title**: Reasoning models predict the next thinking step
- **Narrative**:
  - A classic test: a bat and a ball cost $1.10 together, and the bat costs $1 more than the ball. How much is the ball? The intuitive answer, 10 cents, is wrong: then the total would be $1.20. The right answer is 5 cents. A model that answers straight away makes the same mistake as many people.
  - Reasoning models. OpenAI's o1 (September 2024) was the first; DeepSeek's R1 followed in January 2025. They are trained to think by themselves. After pre-training, the model gets reinforcement learning on problems with a checkable answer, such as maths and code (the same idea as AlphaGo, earlier on the timeline). When the final answer is right, the way of thinking that led to it is rewarded. The model learns to break problems down, check its work and backtrack. It writes a long stretch of hidden thinking tokens before the answer. The user sees a summary or nothing.
  - More thinking gives better answers on hard problems: performance grows with the compute spent at answer time, not only during training. The reasoning_effort parameter of the API sets how much (none, minimal, low, medium, high, xhigh or max; Anthropic and Google offer the same under other names `[verify]`). Not every model supports every value.
  - The price: reasoning tokens are billed at the same price as output tokens, and they take time. A reasoning answer can take seconds to minutes and cost many times more than a direct answer.
  - Use it for maths and logic, code and debugging, planning, long or conflicting documents and agents choosing their next step. Skip it for lookups, classification, extraction, translation and fast high-volume tasks, where it does not help and models can overthink.
- **Visual**: No source line. The bat-and-ball question ("A bat and a ball cost $1.10. The bat costs $1 more than the ball. How much is the ball?") answered twice as two rows, each on its own click:
  - Direct answer: question → "$0.10", marked wrong.
  - Reasoning model (first: OpenAI o1, September 2024): question → a muted, monospace box of hidden thinking tokens, longer than the steps above ("ball = x, bat = x + 1 · 2x + 1 = 1.10 · x = 0.05 · check: 0.05 + 1.05 = 1.10 ✓") → "$0.05", marked right. Label "First: OpenAI o1, September 2024. Trained with reinforcement learning to think by itself".
  - Then, on one click, two cards side by side: "Use reasoning for" (maths and logic, code and debugging, planning, long or conflicting documents, agents choosing their next step) and "Skip it for" (lookups, classification, extraction, translation, fast high-volume tasks; it does not help there and models can overthink).
  - Then, on one click, a navy statement: "Reasoning tokens are billed at the same price as output tokens, and long thinking means many of them."
- **Linked content**:
  - `[added]` [Learning to reason with LLMs](https://openai.com/index/learning-to-reason-with-llms/), OpenAI (September 2024): o1, reinforcement learning and test-time compute
  - `[added]` [DeepSeek-R1: Incentivizing Reasoning Capability in LLMs via Reinforcement Learning](https://arxiv.org/abs/2501.12948) (January 2025)
  - `[added]` Frederick, "Cognitive Reflection and Decision Making" (2005): the bat-and-ball question
- **TODO**: The group will share resources on reasoning models.

---

## 34. MCP servers

- **Section**: Timeline
- **Timeline**: mcp
- **Title**: MCP lets a vendor build the interface once for every agent
- **Narrative**:
  - The problem: every system has its own interface, with REST endpoints, SDKs, authentication and pagination, and it changes with every release. Without a standard every agent builds and maintains an integration with every system: agents times systems.
  - The vendor knows the system best. Ideally the vendor builds the interface once and keeps it in line with its own product.
  - The Model Context Protocol (MCP) is the open standard for that. Anthropic introduced it in November 2024; Claude, ChatGPT, VS Code, Cursor and many others support it. Each system builds one server, each agent one client: agents plus systems instead of agents times systems.
  - Example: GitHub, Atlassian, Notion, Databricks and Snowflake run MCP servers for their own platforms. When Databricks changes its platform, Databricks updates the server and every agent benefits. The agent only sees tools with a name, a description and an input schema, as on the tools slides.
  - Caveat: every connected tool costs tokens in the context, and MCP tools run with the access of the connected user. Connect few, trusted servers.
- **Visual**: No source line. Two diagrams side by side, each on its own click. "Without MCP: agents × systems": three agents, three systems, nine grey lines. "With MCP: agents + systems": three agents, a purple MCP block in the middle, three systems, six lines. Below, on one click, a row of vendor chips with logos (GitHub, Atlassian, Notion, Databricks, Snowflake) under the line "Vendors build the server once".
- **Linked content**:
  - `[added]` [What is the Model Context Protocol?](https://modelcontextprotocol.io/docs/getting-started/intro) and [Architecture overview](https://modelcontextprotocol.io/docs/learn/architecture), modelcontextprotocol.io
  - `[added]` [Databricks: MCP](https://docs.databricks.com/aws/en/generative-ai/mcp/), docs.databricks.com: managed MCP servers
  - `[added]` [TechEx: MCP 101](https://hub.knowledge.dataminded.com/publications/techex/) (Jonny Daenen, Pierre Crochelet)
- **TODO**: `[verify]` the list of companies with an official remote MCP server. The primitives (tools, resources, prompts), the bash plus CLI alternative and the request flow with Databricks were removed after the review: too technical for a first session.

---

## 35. Workflows and agents

- **Section**: Timeline
- **Timeline**: workflows
- **Title**: A workflow fixes the steps, an agent chooses them
- **Narrative**:
  - Not every AI system should be a free agent. Anthropic's distinction: workflows orchestrate LLMs and tools through predefined code paths; agents let the LLM direct its own process and tool use. Two examples show the range.
  - Workflow, prompt chaining: a fixed sequence of calls, each working on the output of the previous one, with optional checks (gates) in between. Example: write an outline, check it against criteria, then write the document. The task splits cleanly into fixed steps, and each call has an easier job. Predictable, testable and cheap.
  - Agent, orchestrator with subagents: a lead agent decides at run time how to split the task and hands the parts to subagents, each with its own clean context that returns only a summary. Claude Code uses subagents to explore a codebase or review code. Flexible for open-ended problems, but with higher cost, higher latency and the risk that errors compound over many steps.
  - Other patterns, mentioned but not drawn. Routing: classify the input and send it to a specialised prompt or model. Parallelisation: run independent calls at the same time and combine the results, by sectioning a task or by voting. Evaluator and optimiser: one call generates, another reviews, and they loop until the result passes.
  - Use a workflow when the task is well defined and predictability matters. Use an agent when flexibility and model-driven decisions matter. Many business processes are best served by a workflow with one or two agent steps. Anthropic's advice: find the simplest solution possible and only add complexity when it measurably improves the outcome.
- **Visual**: No source line. Two cards side by side, each on its own click. Left, "Workflow: prompt chaining. The steps are fixed in code": a diagram of three LLM call boxes in a row (Outline, Check, Write) with a gate between the first two, and the line "Example: outline, check against criteria, write the document." Right, "Agent: orchestrator with subagents. The model chooses the steps": a lead agent box on top with three subagent boxes below, each with its own small context window, arrows back with "summary", and the line "Example: a coding agent that explores a codebase and fixes an issue." At the bottom a navy statement: "Start with the simplest pattern that works. Add autonomy only when it measurably helps."
- **Linked content**:
  - `[added]` [Building effective agents](https://www.anthropic.com/engineering/building-effective-agents), Anthropic Engineering: workflows and agents
- **TODO**: Routing, parallelisation and the four-card overview were removed after the review; they are in git history.

---

## 36. Context engineering

- **Section**: Timeline
- **Timeline**: context
- **Title**: Context engineering decides what the agent sees
- **Narrative**:
  - The LLM inside an agent has three limits. Limited attention: the fuller the context window, the worse the answers, even when the right information is in there. Performance drops by 13.9% to 85% as the context grows, and the optimal range sits well below the maximum window (Du et al.). Frozen: it only knows its training data, up to a cut-off date. Generic: it knows nothing about the company's own data.
  - So what goes into the context is decisive: not too little, or the agent guesses, and not too much, or its attention degrades. Prompt engineering is wording one instruction well. Context engineering is broader: an agent runs many steps, and at every step something decides what goes into the window. The goal is the smallest set of high-signal tokens that makes the right answer likely (Anthropic).
  - The main options, one line each. AGENTS.md: a plain file with the instructions every session needs: how to build and test, the style, the rules. It is always loaded, so keep it short (Claude Code reads CLAUDE.md, the same idea). Skills: a folder with a SKILL.md for one kind of task. Only its name and description (about 100 tokens) are always loaded; the rest is read when the task matches the description, and linked files and scripts only when the instructions point to them. This is called progressive disclosure. Tools and MCP: what the agent can look up and do. Retrieval (RAG): fetch the right documents when needed, paste them into the prompt and let the model answer from them. Subagents: a helper agent that works in its own clean context and returns only a summary, so the main context stays small. Compaction: summarise the oldest part of the history.
  - Four groups after Lance Martin, notes only: write (notes, memory files), select (RAG, tool search, MCP, skills), compress (summaries, compaction), isolate (subagents, sandbox).
- **Visual**: No source line. Everything appears step by step. Left, "Why: three limits of the LLM", three small cards: Limited attention (the LLM degradation chart `img/attention-llm.png`, small), Frozen (knowledge stops at the cut-off), Generic (no company data). Right, "How: curate the context window", a dashed "Context window" box with three rows stacked vertically. Row 1, on its own click: an AGENTS.md chip (always loaded, outlined in purple), next to it a short file (Build: npm run build, Test: npm test, Style: TypeScript, no default exports, Never commit to main.) Row 2, on its own click: a Skills chip (loaded when needed, outlined in purple), next to it a wider SKILL.md snippet (frontmatter with name: pdf, description: Read, fill in and merge PDF files. Use when a task involves a PDF., highlighted in purple, and allowed-tools: Read, Bash(python scripts/*); then "# Working with PDFs", "## Fill in a form" (read forms.md first, then run scripts/fill_form.py; compare the result with examples/filled-form.pdf) and "## Merge or split files" (see reference.md for all options)). No text next to the snippets: the snippet boxes take the full width. Row 3, on its own click: a box with three dots, for the other options (tools and MCP, retrieval, subagents, compaction), which are only in the speaker notes. At the bottom a navy statement: "The goal: the smallest set of high-signal tokens that makes the right answer likely."
- **Linked content**:
  - `[added]` [Effective context engineering for AI agents](https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents), Anthropic Engineering
  - `[added]` [Context engineering for agents](https://rlancemartin.github.io/2025/06/23/context_engineering), Lance Martin: write, select, compress, isolate
  - `[added]` [AGENTS.md](https://agents.md), the generic instructions file for coding agents
  - `[verify]` Du et al., [Context Length Alone Hurts LLM Performance Despite Perfect Retrieval](https://arxiv.org/abs/2510.05381) (arXiv:2510.05381): source of the chart
  - [PXL deck "Agentic AI in Production", slides 39 and 40](https://docs.google.com/presentation/d/16OnOb5z-AYa88YFkt09z9he3psj45-l61xJ3wVDB-AA/edit?slide=id.g3db9eacba3a_0_628#slide=id.g3db9eacba3a_0_628)
- **TODO**: This slide replaces four: limited attention, limitations of the agent, context engineering and skills. Skills lost their own slide on purpose; the folder structure and progressive disclosure are in git history.

---

## 37. AI completes ever longer tasks

- **Section**: History
- **Timeline**: context
- **Title**: Models need less and less handholding as tasks get longer
- **Narrative**:
  - The chart is the answer to a question about the previous slides: how much can we leave to a model? Better models need less handholding: they keep going on their own for longer.
  - METR measures how long a software task can be, in human working time, before a model fails at it half of the time: the 50% time horizon.
  - GPT-2 (2019) and GPT-3 (2020) managed tasks of seconds. GPT-4 (2023) a few minutes. By late 2025 the best models handle tasks that take a human several hours, such as fixing bugs in a small Python library or exploiting a buffer overflow.
  - Over six years the horizon doubled about every seven months, and the pace sped up in 2024-2025. The chart shows Claude Opus 4.5 at almost five hours, with a wide error bar.
  - This is the shift from chatting to acting: a model that can keep going for hours can work as an agent. The earlier slides on tools and the agent loop showed the mechanism; this chart shows how long such a loop can run before it fails.
- **Visual**: The METR chart `img/metr-long-tasks.jpg` (time horizon of software engineering tasks LLMs complete 50% of the time, by release date, GPT-2 to Claude Opus 4.5), centred and as large as possible, with the caption "Software tasks only, completed about half of the time."
- **Linked content**:
  - `[added]` [Measuring AI Ability to Complete Long Tasks](https://metr.org/blog/2025-03-19-measuring-ai-ability-to-complete-long-tasks/), METR (March 2025): the method and the seven-month doubling time
  - Chart via [Simon Willison's weblog](https://static.simonwillison.net/static/2025/metr-long-task-2025.jpg) (2025)
- **TODO**: `[verify]` the Claude Opus 4.5 figure and check whether METR has published a newer chart.

---

## 38. The Turing test today

- **Section**: Timeline
- **Timeline**: turing2
- **Title**: 75 years later, LLMs pass the Turing test
- **Narrative**:
  - Back to where the timeline started. In 1950 Turing proposed the imitation game. In 2025 Cameron Jones and Benjamin Bergen (UC San Diego) ran the standard three-party version: an interrogator chats for five minutes with a human and a machine at the same time and has to say which one is the human.
  - GPT-4.5, prompted to behave like a humanlike persona, was picked as the human 73% of the time, more often than the real human it was compared with. Llama 3.1 405B with the same persona prompt scored 56%. The old baselines were far below: ELIZA, the 1966 chatbot, 23%, and GPT-4o without a persona, 21%. Without the persona prompt GPT-4.5 dropped to 36%.
  - So by Turing's own test, an LLM can pass as a human in a short chat. But the test measures behaviour, not understanding, and not whether the system is useful.
  - That is why the rest of the session is about doing, not talking: agents that use tools to do real work.
- **Visual**: Source line: Jones and Bergen (2025). A horizontal bar chart "How often the interrogator picked this system as the human (5-minute chat, 3 parties)" with a dashed line at 50% ("a coin flip"): GPT-4.5 with a human persona 73%, Llama 3.1 405B with a human persona 56% (both in purple), ELIZA (1966 chatbot) 23% and GPT-4o without persona 21% (lavender). On a click, a navy bar: "The question has moved on: not "can it talk like a human?" but "can it do the work?"". Right of the chart, small: the diagram of the Turing test from the first Turing slide (`img/turing-test-diagram.png`, caption "The test, as Turing proposed it in 1950") and a small portrait of Alan Turing (`img/alan-turing.jpg`).
- **Linked content**:
  - [Jones and Bergen, Large Language Models Pass the Turing Test](https://arxiv.org/abs/2503.23674) (2025)
- **TODO**: `[verify]` the figures against the paper; they come from the abstract and press coverage.

---

## 39. The harness landscape

- **Section**: From LLM to agent
- **Timeline**: agents
- **Title**: Harnesses at different abstraction levels
- **Narrative**:
  - Every agent product is a harness around a model, but they do not all cover the same parts. This map shows eight capabilities in four groups. The model itself is not on the map: the LLM is never part of the harness.
  - Core: the agent loop (call the model, run tools, repeat) and custom agentic workflows (fixed steps, subagents, hooks around the loop). This is the engine.
  - Context management: how the agent takes in the content it needs. Instruction files are the simple system for that: a file such as AGENTS.md or CLAUDE.md that is always loaded into the context. Skills do the same on demand, in layers (progressive disclosure).
  - Interfaces: how the agent reaches the world and gets extended. Generic tools such as bash, file access and web search. MCP servers that offer the tools of other systems. Plugins that bundle skills, MCP servers, hooks and subagents into one installable package.
  - User: the user interface, the way people reach the agent: a terminal, a code editor, a chat app, a visual canvas. Ready-made and low-code products bring one out of the box; with a framework or SDK you build it yourself.
  - Why no column for custom tools: none of the products has that concept. Own tools come in through an MCP server, a skill with a script or a plugin. Only in a framework do you write a tool as a function in code.
  - Three levels per capability. Out of the box: it is there and works as is. Configurable: you set it up with settings, files or forms, without writing code. Custom: you build it yourself in code.
  - Frameworks and SDKs give you the most control and ask for the most code. The Anthropic API SDK is the lowest level: calling the model and defining tools; you write the loop, with the tool runner helper as a shortcut. The Claude Agent SDK has the loop and the generic tools of Claude Code out of the box and lets you configure instruction files, MCP servers, skills, plugins and workflows. Pydantic AI and Agno give you the loop, tool definitions, memory and tracing; the rest is code.
  - Ready-made harnesses, such as Claude Code, GitHub Copilot, OpenClaw and OpenCode, have the loop and the generic tools out of the box. You configure instruction files, skills, MCP servers, plugins (where the product has them) and workflows with subagents and hooks. You cannot change the loop.
  - Low-code tools, Microsoft Copilot Studio and n8n, have the loop and the tools out of the box, and add a visual canvas and a workflow engine with an agent step inside. Skills and plugins are not their vocabulary.
  - The more is out of the box, the faster you start and the less you can change. The more is custom, the more control you have and the more you maintain. Pick the level that fits the own stack and the people who will maintain it. The landscape changes every few months.
- **Visual**: No source line. A coverage matrix with five columns, each with a line and a label above it: Agent loop, Skills, Tools (generic tools), MCP servers and User interface. The first row sits right under the column labels. Custom agentic workflows, instruction files and plugins are left out. No LLM column and no axis. Rows, grouped under three pills that appear on their own click, frameworks on top (Framework and SDK, Ready-made, Low-code), with the logo (`img/logos/`, a Phosphor icon for OpenCode and Agno): Anthropic API SDK, Pydantic AI, Agno, Claude Agent SDK | GitHub Copilot, Claude Code and Claude apps, OpenClaw, OpenCode | Microsoft Copilot Studio, n8n. Each cell has one of three levels: dark purple (out of the box), light purple (configurable: settings, files, forms) or the lightest tint without an edge (custom: you build it in code). A legend at the bottom, visible from the start.
- **Linked content**:
  - `[added]` [AI-Assisted Coding Workshop](https://hub.knowledge.dataminded.com/publications/courses/ai-assisted-coding-workshop/)
  - `[added]` [Pydantic AI](https://ai.pydantic.dev/), [Agno](https://www.agno.com/), [OpenClaw](https://openclaw.ai/), [OpenCode](https://opencode.ai/): project sites
  - Logos: [Lobe Icons](https://github.com/lobehub/lobe-icons) (MIT). The logos are trademarks of their companies.
- **TODO**: `[verify]` which level each product offers per layer (the cells are a first draft) and the descriptions and licences of each harness; this changes every few months.

---

## 40. Accessing the models and what it costs

- **Section**: Timeline
- **Timeline**: agents
- **Title**: Pick and choose your setup
- **Narrative**:
  - An application can reach a model in several ways, and every route comes with its own cost model. The routes line up on a build versus buy spectrum, from software as a service to infrastructure you run yourself.
  - Buy: a subscription with a vendor, such as Claude or Codex. The user works in the vendor's own app and reaches the vendor's models directly, with no application of your own in between (Claude Pro and ChatGPT Plus about $20 a month; GitHub Copilot and Cursor work the same way). Fixed price per seat with usage limits. It is the simplest and the most bought option, but flat-rate subscriptions are the most subsidised.
  - Pay per token: the API, directly from the vendor (also when your own app calls it, which is billed per token and not per user) or through a cloud platform (AWS Bedrock, Azure AI Foundry, Google Vertex AI) or a custom platform (Databricks, Snowflake, OpenRouter). Input tokens (everything sent, including the full history on every call) and output tokens (about five times more, reasoning tokens included) are billed per million. Cached input costs about a tenth. Cloud platforms add the existing contract, access control and EU regions.
  - Router in between: a gateway such as LiteLLM (a proxy a company runs itself) puts hundreds of models behind one API key, to compare models, fall back when a provider is down and centralise budgets. Because most routes accept the same OpenAI-style request, switching often means changing the URL, the key and the model name.
  - Open-weight hosting: providers such as Groq, Together AI and Scaleway (EU) host open models and charge per token, without own GPUs.
  - Build: self-hosted with vLLM on own GPU servers or Ollama on a laptop. No per-token price, but the cost of GPUs, power and people, full control, and full responsibility for scaling and updates. Reserved capacity sits in between: cloud platforms rent dedicated model capacity for a fixed fee, worth it at high, constant load.
  - Four dimensions line up on the right. Buy versus build: the further down, the more you run yourself. Cost model: subscription per user, pay per token or own hardware. Model type: commercial models (closed, only through the vendor or a platform that offers them) versus open-weight models (you can download and host them yourself). Who sees your data (security): With a vendor subscription or API the data goes to the vendor, so check retention and training terms; a cloud or custom platform keeps it inside your own account, region and access control; an open-weight host is a third party, with EU options; self-hosted never leaves you. `[verify]` per vendor and plan.
  - The real cost is higher than the price. The vendors are funded by investors and run at a loss: OpenAI is projected to burn about $14 billion in 2026 (Axios), and according to SemiAnalysis Claude subscriptions use 42% of Anthropic's inference compute but bring in 10% of its revenue. At the same time the price for the same capability falls 5 to 10 times a year. Build a business case that still works if prices go up.
- **Visual**: A diagram from left to right, each part on its own click. On top, on the first click: a box "Vendor subscription" (Claude with the Claude icon, not the Anthropic logo, and Codex) with the cost "Subscription per user". On its left a small navy box "Harness" with the Claude and OpenAI icons, joined to it by one line, separate from your own harness below. Below it, left: your own harness. In the middle an optional router box (LiteLLM) with lines to five provider boxes on the right, each with logos (`img/logos/`): Vendor API (Anthropic, OpenAI, Gemini), Cloud platform (AWS Bedrock, Azure AI Foundry, Google Vertex AI), Custom platform (Databricks, Snowflake, OpenRouter), Open-weight hosting (Groq, Together AI, Scaleway), Self-hosted (vLLM, Ollama). To the right of every box one column that changes on every click: each click shows the next column in the same place and replaces the previous one, all four in the same styling, under the headers "Buy vs build", "Cost model", "Model type" and "Who sees your data" (no arrow any more). Vendor subscription: Buy, subscription per user, commercial, Vendor. Vendor API: Buy, pay per token, commercial, Vendor. Cloud platform: Buy, pay per token, commercial and open weight, You in your cloud. Custom platform: Buy + build, pay per token, commercial and open weight, You in your platform. Open-weight hosting: Buy + build, pay per token, open weight, The host. Self-hosted: Build, own hardware, open weight, Only you. The optional router box (LiteLLM) is small, with a gap to the lines. The four columns appear one by one, each on its own click after the providers, to keep the slide light. No callout at the bottom: the point that the real cost is higher than the price is made in the narrative.
- **Linked content**:
  - `[added]` [AI companies like OpenAI, Google cover costs. But not forever.](https://www.axios.com/2026/03/12/ai-models-costs-ipo-pricing), Axios (March 2026)
  - `[added]` [Anthropic Claude subscription plan provides more value than OpenAI's, study says](https://www.theregister.com/ai-and-ml/2026/10/06/anthropic-claude-subscription-plan-provides-more-value-than-openais-study-says/5301470), The Register (October 2026), citing SemiAnalysis
  - `[added]` [OpenRouter](https://openrouter.ai/) and [LiteLLM](https://github.com/BerriAI/litellm): routers
  - `[verify]` [AWS Bedrock](https://aws.amazon.com/bedrock/), [Azure AI Foundry](https://azure.microsoft.com/en-us/products/ai-foundry), [Google Vertex AI](https://cloud.google.com/vertex-ai): which labs each platform offers
  - Logos: [Lobe Icons](https://github.com/lobehub/lobe-icons) (MIT) and [Simple Icons](https://simpleicons.org/) (CC0). The logos are trademarks of their companies.
- **TODO**: `[verify]` all prices and plan details against the official pricing pages. This slide combines the old slides "Model inference" and "LLM costs"; the pricing table (seat plus credits, per outcome, reserved capacity) is in git history.

---

## 41. Cost and privacy

- **Section**: Timeline
- **Timeline**: agents
- **Title**: Before you choose...
- **Narrative**:
  - The route you pick decides how you pay and who sees your data.
  - Subscription: fixed price per user per month with usage limits (Claude Pro about $20, Max $100 or $200), in the vendor's apps. Not the real price: subsidised by investors.
  - Per token: every API. Claude Sonnet $3 per million input tokens, $15 per million output, reasoning billed as output. Every call resends the whole conversation, so agents get expensive fast.
  - Privacy, from least to most control: the vendor, a third-party host (EU options), your own cloud or data platform, self-hosted.
- **Visual**: Two halves. Cost: two ways to pay, Subscription vs Per token, with the Claude prices (Input $3, Output $15, Reasoning $15 per million tokens). Privacy: who sees your data, four steps from The vendor to Only you.

---

## 42. AI in systems

- **Section**: History
- **Timeline**: agents
- **Title**: If you don't want to choose
- **Narrative**:
  - ChatGPT made AI visible as a chat window, but most AI now reaches people in other forms. Six real examples, from very visible to invisible.
  - Chat app: Claude, ChatGPT or Gemini as a separate app. Powerful and general, but the user has to bring the question and copy in the context.
  - Assistant in a work tool: the AI sits where the work happens and already sees the context. Microsoft 365 Copilot does this in Word, Excel, Outlook and Teams, and Gemini does it in Gmail and Google Docs.
  - Agent in a work tool: GitHub Copilot code review reads a pull request, finds problems such as a typo that breaks type checking and proposes a fix the developer can apply with one click. It acts on its own and the developer decides.
  - Feature in a product: the AI disappears behind a button. GitHub writes the summary of a pull request, Notion summarises a page, a CRM drafts a reply. The user does not see a model or a chat at all.
  - Chatbot for customers: the company puts an assistant in front of its own customers. Amazon Rufus answers product questions from the catalogue, the reviews and the web. This is also where it goes wrong most visibly: a wrong answer here is a wrong answer to a customer.
  - Enterprise application: business software vendors build an assistant into their products. SAP Joule is the assistant across the SAP portfolio, and Salesforce has Agentforce.
  - Behind all six sits the same thing: an API call to an LLM. The rest of the session opens that box.
- **Visual**: No source line. A 3 × 2 grid of cards, each with a real screenshot on top and two lines under it (kind and product), no explanation text:
  - Chat app: the welcome screen of the Claude app (`img/integ-claude-welcome.png`, Wikimedia Commons, public domain, a screenshot from November 2024 with Claude 3.5 Sonnet).
  - Assistant in a work tool: Microsoft 365 Copilot (`img/integ-m365-copilot.png`, from the Microsoft 365 documentation on GitHub).
  - Agent in a work tool: GitHub Copilot code review (`img/integ-copilot-review.png`, a review comment with a suggested change, from GitHub Docs).
  - Feature in a product: GitHub pull requests (`img/integ-copilot-pr.png`).
  - Chatbot for customers: Amazon Rufus (`img/integ-rufus.png`).
  - Enterprise application: SAP Joule (`img/integ-sap-joule.png`, from the SAP TechEd 2025 AI166 workshop repository).
- **Linked content**:
  - Claude welcome screen: [Wikimedia Commons](https://commons.wikimedia.org/wiki/File:Claude_AI_website_screenshot.webp) (public domain)
  - GitHub screenshots: [GitHub Docs](https://github.com/github/docs) (CC BY 4.0): `copilot-description-suggestion.png`, `code-review/review-comment@2x.png`
  - Microsoft 365 Copilot screenshot: [Microsoft 365 documentation](https://github.com/MicrosoftDocs/microsoft-365-docs), `microsoft-365-copilot-app-screenshot.png`
  - SAP Joule screenshot: [SAP-archive/teched2025-AI166](https://github.com/SAP-archive/teched2025-AI166), `j4c-landing.png`
  - Amazon Rufus screenshot: [About Amazon, Rufus](https://www.aboutamazon.com/news/retail/amazon-rufus) (press image, cropped)
- **TODO**: `[verify]` the usage rights of the screenshots before sharing the deck outside Dataminded (Amazon press image, SAP workshop image, GitHub Docs, Microsoft Learn), and that SAP Joule and Salesforce Agentforce are described correctly.

---

## 43. Models beyond text

- **Section**: Timeline
- **Timeline**: agents
- **Title**: Specialised models handle images, sound and decisions
- **Narrative**:
  - Not every model generates text. From 2021 the same recipe, large models trained on huge data, is applied to other kinds of data: DALL-E (2021) for images, Whisper (2022) for speech, and later video models such as Sora and Veo. They are used the same way: an API call with an input and a few parameters.
  - Images and video: describe the result in text and the model creates it. Diffusion models start from noise and remove it step by step until the picture matches the description.
  - Speech: speech to text (Whisper, open weight, runs locally), text to speech and realtime voice models that listen and talk at the same time, without converting to text first.
  - Embeddings: a model that turns text into a vector that captures its meaning, the same vectors as in the LLM architecture. They generate nothing, but they power search by meaning and RAG (retrieval augmented generation: look up passages first, give them to the model) later in this session.
  - System 1 decisions: the newest category. Jev from TypeSafe AI (launched 15 September 2026) never writes text. It returns a typed decision, a choice, a score or a probability, for the many quick calls around an LLM: routing, moderation, triage. The name comes from Kahneman's fast, intuitive System 1. TypeSafe's claims on speed and cost are vendor figures.
  - Frontier LLMs increasingly do several of these in one model (multimodal). Specialised models are still often better or cheaper for one task.
- **Visual**: No source line. Four compact cards in a row, each with a Phosphor icon, a title, an input to output line and two example names with logos: Images and video (text to image or video; GPT Image, Veo), Speech (audio to text and back; Whisper, ElevenLabs), Embeddings (text to vector; text-embedding-3, Gemini Embedding; "powers search and RAG"), System 1 decisions (text to decision; Jev; "routing, moderation, triage"). Logos from `img/logos/`.
- **Linked content**:
  - `[added]` [What is Jev? TypeSafe's System One AI model explained](https://digitalstrategy-ai.com/2026/09/18/jev-system-one-model) and [Jev and System One models: a semantic if statement for your code](https://www.dsebastien.net/jev-and-system-one-models-a-semantic-if-statement-for-your-code/): secondary sources
  - `[verify]` provider pages of the listed models
- **TODO**: `[verify]` the model names, they change every few months, and the DALL-E and Whisper years.

---

## 44. Agentic capabilities

- **Section**: Agentic capabilities
- **Type**: Section divider
- **Visual**: Subtitle "Where agents deliver value today".

---

## 45. Three areas

- **Section**: Agentic capabilities
- **Title**: 3 agentic use cases
- **Narrative**:
  - Three areas where we see agents work in practice. Each gets a few slides; talk to your data has its own module in the AI Academy.
  - Terms in the cards. Coding agent (software delivery card): an agent that reads, writes, runs and reviews code. SDLC (software delivery card): the software development life cycle: plan, build, test, review, release and operate. Text-to-SQL (talk to your data card): the LLM turns a question in plain language into a SQL query. Headless BI (talk to your data card): a semantic layer with the metric definitions, separate from any dashboard tool, so an agent asks for a metric and gets the official number. Dark factory (business process automation card): a process that runs with almost no humans in the loop, like a factory that runs with the lights off because no people work in it. Most organisations are far from that.
- **Visual**: Three numbered cards with icons:
  1. Agentic software delivery: agents write, test and review code. Term pills: Coding agent, SDLC.
  2. Talk to your data: business users ask questions to data in plain language. Term pills: Text-to-SQL, Headless BI.
  3. Business process automation: agents take over steps between systems that need judgement. Term pill: Dark factory.
  The terms are only named on the slide, as pills; the definitions are in the speaker notes.

---

## 46. Why agentic software delivery is a hot topic

- **Section**: Agentic software delivery
- **Title**: Coding agents
- **Narrative**:
  - Code is the domain where agents made the biggest leap, for four reasons.
  - First, developers are tech people. They adopt new tools quickly, try them on their own work and share what works, so the feedback loop between builders and users is short.
  - Second, programming languages are structured. Strict syntax and clear conventions make code easy for a model to read, write and refactor, and a compiler or type checker rejects what is invalid.
  - Third, the outcome is verifiable. Tests, compilers and linters give a fast, objective pass or fail. The agent loop can check its own work and correct itself, which is what makes a long autonomous run possible.
  - Fourth, there is a lot of material on the internet: open-source code, documentation and question sites such as Stack Overflow. Models were trained on huge amounts of it.
  - The developer desktop shows how fast this moved, in five steps. At the start of ChatGPT we copied code from a chat window and pasted it into VS Code. Then the agent moved into the editor, in a panel on the right-hand side. That panel grew until the agent took up half of the screen. Now many developers work in a full agent view in the terminal, with a tool such as Claude Code. The latest step is several agent windows in parallel, for example in tmux or a similar tool, each working on its own task.
  - The bottleneck shifts from writing code to specifying what to build and reviewing what was built.
- **Visual**: No source line. Top: the caption "Why?" (with the first card) and four cards in a row, each on its own click, with only a heading and an icon: Fast adopters, Structured languages, Verifiable outcome and Plenty of examples. The explanation of each is in the speaker notes. Bottom, only after the fourth card: the caption "The developer desktop, step by step" (it appears together with the first picture, not before) and five hand-drawn pictures in the style of the slide 25 pictures, with an arrow between them, each on its own click: (1) `img/desk-1-paste.png` Caption "IDE copy paste": a chat window and an editor with a "copy and paste" arrow; (2) `img/desk-2-sidebar.png` Caption "IDE": an editor with a narrow agent panel on the right; (3) `img/desk-3-half.png` Caption "IDE": the agent panel takes half of the window; (4) `img/desk-4-terminal.png` Caption "terminal": a full terminal agent view; (5) `img/desk-5-parallel.png` Caption "terminals": four agent panes in a terminal multiplexer. Below the pictures, each on the same click as its picture: the logos of the tools shown (ChatGPT and VS Code under picture 1, VS Code under pictures 2 and 3, Claude under pictures 4 and 5, plus cmux under picture 5; `img/logos/openai.svg`, `vscode.svg`, `claude.svg`, `cmux.png`), and under the logos a timeline with a dot per picture: Start of ChatGPT, Start of 2024, End of 2024, Mid 2025, Start of 2026. After the last dot the line turns into a dashed line to show the future. `[verify]` the dates.
- **Linked content**:
  - `[added]` [AI-Assisted Coding Workshop](https://hub.knowledge.dataminded.com/publications/courses/ai-assisted-coding-workshop/)
  - `[added]` [Lightning & Breakfast: Development with AI special](https://hub.knowledge.dataminded.com/sessions/facts-and-breakfast/2026/lightning-and-breakfast-development-with-ai-special/)
- **TODO**: `[verify]` the order and the wording of the five desktop steps.

---

## 47. Vibe coding vs full SDLC

- **Section**: Agentic software delivery
- **Title**: Vibe coding vs SDLC
- **Narrative**:
  - Vibe coding is a term by Andrej Karpathy from February 2025: describe what you want, accept whatever the agent produces and never read the code. The meme says it with a smile: open the editor, prompt the AI, get a bunch of errors, ask the AI to fix them, and now it is somehow worse. For a prototype or a personal tool that is fine. For production code, speed without control creates technical debt faster than ever.
  - The right-hand picture is from Birgitta Böckeler's article on harness engineering on martinfowler.com. It shows what a full software development life cycle adds, over time. A harness is everything in an agent except the model: agent equals model plus harness. For coding agents the article looks at the controls a team builds around the agent it buys.
  - Guides steer the agent before it acts, which is feedforward: on the left an LSP, architecture.md, AGENTS.md, a knowledge graph through MCP, a how-to-test command and API docs. Sensors observe after it acts, which is feedback, and they run at four moments: during the initial generation, in the self-correction loop (code review, eslint, semgrep, test coverage, dependency checks), in human review and in the pipeline after integration, where mutation testing and architecture review join in. Pink marks inferential controls, teal marks computational ones. A harness needs both. With only feedback, the agent repeats the same mistakes. With only guides, we never learn whether the rules work.
  - The controls come in two kinds. Computational controls, such as tests, linters and type checkers, are fast and deterministic. Inferential controls, such as AI code review, are slower, more expensive and less certain. We run cheap checks early, in the self-correction loop, and expensive ones later in the pipeline, such as mutation tests and architecture review.
  - After integration the pipeline gives feedback again. The arrow in the picture shows the loop: humans or self-correcting agents create new commits based on the pipeline feedback.
  - The human steers by improving the harness. When a mistake keeps coming back, we improve a guide or a sensor so it becomes less likely. The harness does not remove the human. It directs human attention to where it matters most.
  - The article names three things a harness regulates: maintainability, which is the easiest to cover with computational sensors, architecture fitness, and behaviour, which is the hardest and still unresolved. Codebases with strong types and clear module boundaries are easier to harness.
  - This links back to the earlier slides: AGENTS.md and skills are guides, and the harness landscape slide shows how much of this each product gives out of the box.
- **Visual**: Two cards next to each other, each on its own click. Left, "Vibe coding": the meme "how to be a vibe coder" (`img/vibe-coder-meme.png`, six panels: open the code editor, prompt the AI, view the output, get a bunch of errors, ask the AI to fix them, now it is somehow worse) (from [programmerhumor.io](https://programmerhumor.io/ai-memes/how-to-be-a-vibe-coder-g2lw), not credited on the slide). Right, "Full SDLC with a harness": the picture from the article (`img/sdlc-feedforward-feedback.png`, supplied by the team as `images/sdlc.png`): feedforward guides on the left (LSP, architecture.md, /how-to-test, AGENTS.md, MCP knowledge graph, /xyz-api-docs) feeding the coding agent over time, feedback sensors on the right in four stages (initial generation, self-correction loop, human review, pipeline), a loop arrow from the pipeline back to the agent, inferential controls in pink and computational ones in teal. No schematic of our own.
- **Linked content**:
  - `[added]` [Harness engineering for coding agent users](https://martinfowler.com/articles/harness-engineering.html), Birgitta Böckeler, martinfowler.com: guides and sensors, computational and inferential controls, the steering loop and the change lifecycle
  - `[added]` [TechEx: AI code reviews with CodeRabbit and Sourcery](https://hub.knowledge.dataminded.com/publications/techex/season-2/ai-code-reviews-with-coderabbit-and-sourcery/) (Hannes De Smet)
  - `[added]` [Data Playbook S1E2: What not to build with AI](https://hub.knowledge.dataminded.com/publications/the-data-playbook/season-1/ep2-what-not-to-build-with-ai-avoiding-the-new-technical-debt-in-data-driven-organizations/)

---

## 48. What makes talk to your data hard

- **Section**: Talk to your data
- **Title**: Talk to your data
- **Narrative**:
  - Left, the dream: Sofie, a sales manager, asks a data assistant about net revenue per region and a follow-up about France (taken over from the Talk to your data module, the numbers are illustrative). Right, the different roles around such an answer.
  - Coding has tests as guardrails. Analytics often has a single correct answer from a single correct source, and no automatic way to prove an answer is right.
  - Talking to your data involves different roles. The data consumer, Sofie here, asks business questions in plain language instead of filing a BI ticket. The data engineer explores unfamiliar input data and checks the health of pipelines and tests, without reading schemas or orchestrator logs. The data owner owns the data product, sees who uses it and which questions are asked most, and uses that for the roadmap.
  - The session Talk to your data, later this week, goes deep into this: the roles are the section "The dream" of that module, and the difficulties (entity ambiguity, stale data, retrieval failure) are its section on reality.
- **Visual**: No source line. The conversation appears first; then the caption "Different roles" with three cards stacked vertically, each on its own click, with the icon and the title next to each other: Data consumer (asks business questions in plain language, without filing a BI ticket), Data engineer (explores unfamiliar data and checks pipeline health, without reading schemas or logs), Data owner (sees who uses the data product and which questions are asked most, and plans the roadmap). Below, a purple line "See the session Talk to your data". Left, on one click: the conversation of Sofie (sales manager, `avatars/person-6.png`) with the data assistant, as on the Data Consumer slide of the Talk to your data module (`TTYD/slides.md`): net revenue per region last quarter compared to target, then why France is below target (illustrative numbers).
- **Linked content**:
  - AI Academy module "Talk to your data" (`TTYD/`)
  - `[verify]` [How Anthropic enables self-service data analytics with Claude](https://claude.com/blog/how-anthropic-enables-self-service-data-analytics-with-claude)

---

## 49. Text-to-SQL and RAG

- **Section**: Talk to your data
- **Title**: Data platforms ship talk to your data out of the box
- **Narrative**:
  - Two kinds of data need two different approaches. Tables are structured: the LLM does not get the data, it gets tools. It writes SQL, the data warehouse runs it, and the rows come back, in as many rounds of tool calls as it needs. Then the LLM gives the answer. There is one right answer, so the quality of the context matters: the schema, a semantic layer with metrics defined once, and verified queries. The Talk to your data module goes deep into this.
  - Documents are unstructured: PDFs, wiki pages, tickets, emails. Here we use retrieval augmented generation. A retriever finds the passages that match the question, and the LLM answers from those passages. In parallel, and in advance, an embedding model turns the documents into vectors that the retriever searches. The core idea is easy, but making a useful implementation is hard: how we split documents into chunks, which embeddings we use, how we rank and how we check the answer. The RAG diagram follows the one in the PXL deck, slide 17.
  - The big data platforms ship the text-to-SQL part ready-made: a semantic model plus a chat agent plus the platform's access control. Databricks has Metric Views and Genie spaces, packaged for business users in Databricks One. Snowflake has Semantic Views and Cortex Agents, packaged as Snowflake Intelligence. Fabric has Power BI semantic models and Fabric data agents. All three follow the same pattern: a semantic model as the source of truth, an agent on top.
- **Visual**: No source line. Top, two cards next to each other, each on its own click, with a diagram and no text under it. Left, "Structured data: text-to-SQL": Question → LLM (writes SQL) → Answer, with a Data warehouse below the LLM and a two-way arrow "tool calls: SQL and rows" between them. Right, "Unstructured data: RAG": Question → Retriever → LLM (answers) → Answer, the question also going straight to the LLM, and, as a parallel step below, Documents → Embedding model, with an arrow "vectors" up to the Retriever ("indexing, in advance"). No vector index block. Redrawn after the PXL deck, slide 17. Bottom, on one click, under the caption "Data platforms ship this out of the box", three tiles, each with the logo, a screenshot and one line: Databricks (`img/databricks-one-genie.gif`, Metric Views and Genie spaces in Databricks One), Snowflake (`img/snowflake-cowork.png`, Semantic Views and Cortex Agents in Snowflake Intelligence) and Microsoft Fabric (`img/fabric-data-agent.png`, Power BI semantic models and Fabric data agents). Screenshots and logos taken over from the Talk to your data module.
- **Linked content**:
  - [PXL deck "Agentic AI in Production", slide 17](https://docs.google.com/presentation/d/16OnOb5z-AYa88YFkt09z9he3psj45-l61xJ3wVDB-AA/edit?slide=id.g3db9eacba3a_0_581#slide=id.g3db9eacba3a_0_581)
  - AI Academy module "Talk to your data" (`TTYD/`)
  - `[added]` [TechEx: Snowflake Intelligence, the end of dashboards?](https://hub.knowledge.dataminded.com/publications/techex/season-2/snowflake-intelligence-the-end-of-dashboards/) (Jelle De Vleminck)
  - `[added]` [TechEx: Metric Views in Databricks, the missing layer for AI agents](https://hub.knowledge.dataminded.com/publications/techex/season-2/metric-views-in-databricks-the-missing-layer-for-ai-agents/) (Stefan Van Raemdonck)
  - Databricks One: https://www.databricks.com/blog/introducing-databricks-one
- **TODO**: `[verify]` the Snowflake CoWork name and the Microsoft Fabric tile.

---

## 50. Automate business processes

- **Section**: Business processes
- **Title**: Dark factory
- **Narrative**:
  - A business process is a series of steps that people repeat for every case: a claim comes in, an invoice arrives, a customer sends an email. Business process automation means a computer does steps of that process instead of a person.
  - We know classic automation: IT automation, scripts, workflow tools and RPA, robotic process automation. It handles steps with fixed rules and known inputs. It is deterministic, fast and repeatable, but it breaks when the input is messy, such as a free-text email or a scanned form.
  - An agent adds the steps that need reading and judgement. It perceives the context, reasons over messy information, decides and calls tools to act. The diagram shows an insurance claim. The customer submits a claim, IT automation validates the data, three agent steps assess fraud and risk, decide the settlement and draft the closing letter, and IT automation executes the payout. The claim is paid in minutes. This is straight-through processing: no person touches the case, and it takes seconds to minutes instead of days.
  - The human stays in the loop. In the example about 5% of the cases are complex, disputed or high-value. The agent escalates those, and an expert handles them and stays accountable. The 5% is an illustration from our own material, the real share depends on the process and on how much we trust the agent.
  - Agents, IT automation and humans go hand in hand. We use each where it is strongest: fixed rules for the predictable steps, agents for the judgement steps, people for accountability and hard cases.
  - The goal is to apply AI to reduce manual work and the throughput time of jobs.
- **Visual**: No source line. A process drawn as seven boxes in a row, with a small label above each: New claim submitted (customer), Validate data (IT automation), Assess fraud and risk, Decide settlement and Draft closing letter (AI agent, purple), Execute payout (IT automation) and Paid in minutes (outcome, navy). On the first click a dashed box "Human in the loop: complex, disputed or high-value claims, about 5% of cases" appears below the three agent steps, with dashed arrows "escalates when unsure". On the second click three cards explain the roles: Standard IT automation (fixed rules and known inputs, deterministic, fast, repeatable), AI agent (reads messy information, reasons, decides, calls tools) and Human in the loop (stays accountable, handles the escalated edge cases).
- **Linked content**:
  - [Dataminded Facts & Breakfast: In Touch, 26 June 2026](https://hub.knowledge.dataminded.com/sessions/facts-and-breakfast/2026/2026-06-26-f-and-b-in-touch/) (internal): the claims example, "AI agents go hand-in-hand with humans and IT automation"
- **TODO**: `[verify]` the 5% and the step names, they are illustrative.

---

## 51. What's next this week

- **Section**: Intermezzo
- **Title**: What's next this week
- **Narrative**:
  - Between the two parts: the foundations are done, next we build a small harness of our own. Where the topics come back in depth during the week, on the same day cards as the wrap-up.
- **Visual**: The day cards of the wrap-up slide "What's next this week", imported from `pages/82-whats-next.md` (no copy), with the section tag "Intermezzo". Replaces the week grid (decision 25 Nov).
- **Linked content**: What's next this week (wrap-up)
- **TODO**: the Monday-morning card says "you built J5", which is early at this point in the deck. Decide whether that is fine for both uses.

---

## 52. Build your own agent

- **Type**: Section divider
- **Title**: Build your own agent
- **Narrative**:
  - `[added]` Part two of the session. Welcome. Now we open the black box of an agent, then build our own. It starts with a train ride. Laptops open, with a Codespace or a local clone of this repo; we set it up together in the first lab. No laptop? Pair up: half the fun is watching the traffic together.
- **Visual**: Section divider (gradient, centred): title "Build your own agent" and the line "Put a proxy on the wire, read every call, then build a minimal coding agent".

---

## 53. Who am I

- **Section**: Build your own agent
- **Title**: Who am I
- **Narrative**:
  - `[added]` Short intro, one minute. Who I am, what to ask me about, and the AI tools I actually use every day: Fireflies for meeting notes, Claude on desktop, web and voice, and Claude Code for code, slides and this very lab. Ask me about our internal brain: how we bring Dataminded's data and knowledge together so agents can use it.
- **Visual**: `[added]` Left: portrait whose head comes out of a lavender circle (public/img/jonny2.png, not cropped). Right: "Jonny Daenen", "Knowledge Lead and Partner at Dataminded · since 2021"; label "Ask me about" with chips Data platforms, Data products, Data & AI strategy and a navy chip "Our internal brain: data and knowledge"; label "AI I use every day" with chips (Phosphor icon + name): Fireflies, Claude desktop and web, Claude voice, Claude Code; label "Fun fact" in the same purple label style, then "I once performed on the same stage as Eddy Wally". No logos.

---

## 54. Today you build the harness

- **Section**: Build your own agent
- **Title**: Today you build the harness
- **Narrative**:
  - `[added]` The goal first, before any story (review 20 Nov). This is Stefan's picture of an agent (slide 27): an entrypoint, the harness (orchestration, tools, memory) and the LLM. Today you build the harness box yourself. In J5 the entrypoint is your terminal, the orchestration is a while loop, the memory is a Python list you resend every turn, and the tools are bash and a few file tools. Claude Code has the same parts, only much bigger. Today you build J5, about 90 lines, and you'll see every call it makes in the proxy. Then: how I found out how much Claude Code hides, on a train.
- **Visual**: `[added]` Left: the HarnessSchema component (components/HarnessSchema.vue, a copy of Stefan's slide 27 schema in larger type) with the Harness frame highlighted in coral and the boxes relabelled: Your terminal, A while loop, A list you resend, bash and files, Any model. Right, three cards: "The Harness Strikes Back! Same picture as in part 1."; click 1 "Claude Code: the same parts, only much bigger."; click 2, navy: "Today: J5. About 90 lines of Python. You see every call." (J5 introduced explicitly, review Jesus 23 Nov.)

---

## 55. Where we end up: J5

- **Section**: Build your own agent
- **Title**: Where we end up: J5, our own agent
- **Narrative**:
  - `[added]` Before the story, the destination. J5 v2 (maxi) running in a terminal: the version you'll have by the end of today. I ask how many Python files there are; J5 thinks, asks to run a bash command, I say y, it reads the result and answers. When I quit, it prints the tokens and the cost. Click the terminal to replay. The replay is scripted; the live version is the same, just slower on a laptop model.
- **Visual**: `[added]` Left: the J5Demo component (components/J5Demo.vue), a dark terminal window that replays a session when the slide opens, with J5's own colours: the launch command, the purple welcome line, the cyan "s01 >>" prompt typing a question, the grey "⠋ J5 is thinking..." spinner, the yellow bash tool call, the cyan "Allow ...? (y/n)" with "y", the tool output, the purple "🌪️" answer, the grey timing, then "q", the red goodbye and the blue token and cost lines. Click to replay. Right: five short steps with icons: You ask, J5 thinks, It asks to run a tool, You say y or n, It answers, with the cost.
- **Linked content**: lab/agent/maxi/j5_02_tools.py

---

## 56. Belgian trains

- **Section**: The story
- **Type**: Statement
- **Title**: What do you hate most about the Belgian trains? 🤔
- **Narrative**:
  - `[added]` A question to the room before the train story. Let a few people answer (delays, crowds, cancellations...). Mine: the reception. That is where the story starts.
- **Visual**: `[added]` Statement slide, only the question, "the Belgian trains" in purple.

---

## 57. Once upon a time

- **Section**: The story
- **Title**: Once upon a time, on a train…
- **Narrative**:
  - `[added]` I take the train between Diest and Aarschot: terrible cell reception, so I wanted a model on my laptop. Click 1: LM Studio with Qwen 3.5 9B (about 6 GB), chatting offline, fast enough. Click 2: in developer mode LM Studio runs a local server on port 1234 that speaks the Anthropic API, the same POST /v1/messages Claude Code uses. That gave me an idea. (Merged from three slides after the 20 Nov review.)
- **Visual**: `[added]` Left: three steps stacked, the current one highlighted per click: Local models plz! (no reception between Diest and Aarschot; I want a small, fast model on my laptop), LM Studio + Qwen (a 9B model, 6 GB, chatting offline), It has a server (speaking the Anthropic API). Right: one large screenshot that swaps per click: the "Connection lost" message (public/img/story-no-connection.png), the LM Studio model picker with Qwen3.5 9B (story-lmstudio-models.png), then the local server running on 127.0.0.1:1234 above the supported endpoints with Anthropic-compatible POST /v1/messages (story-lmstudio-server.png, story-lmstudio-endpoints.png).
- **TODO**: Image missing: a photo of the train (Diest–Aarschot line), with a no-signal icon. Add it to `public/img/` and replace the placeholder.

---

## 58. Claude Code on Qwen

- **Section**: The story
- **Title**: So I pointed Claude Code at it
- **Narrative**:
  - `[added]` Claude Code reads its API address from ANTHROPIC_BASE_URL. Point it at LM Studio and pass the local model name. Two extra settings make it work: CLAUDE_CODE_MAX_CONTEXT_TOKENS must match the context length you loaded the model with (Claude Code doesn't know this model and would assume 200k), and `-mid_conv_system` stops Claude Code from sending a system message mid-conversation, which LM Studio refuses with a 400. Then: say "hi".
- **Visual**: `[added]` Top: the command in a large navy code block, one variable per line: `ANTHROPIC_BASE_URL=http://127.0.0.1:1234`, `ANTHROPIC_AUTH_TOKEN=local`, `CLAUDE_CODE_MAX_CONTEXT_TOKENS=65536`, `CLAUDE_CODE_MODEL_CAPABILITIES=-mid_conv_system`, `claude --model qwen/qwen3.5-9b`. `[changed]` Top: the one-line command `ANTHROPIC_BASE_URL=http://127.0.0.1:1234 claude --model qwen/qwen3.5-9b` (the two extra settings are in the notes). Below: the anchor drawing (HarnessSchema) again, review Jesus 23 Nov: agent frame "All on my laptop", harness frame "Claude Code" (its tools, its loop, its memory), entry Terminal: "hi", LLM "Qwen 3.5 9B in LM Studio :1234"; harness and LLM highlighted.
- **Linked content**: From the meetup talk runbook (ai-meetup-harness-workshop/talk-runbook.md)

---

## 59. The wait

- **Section**: The story
- **Type**: Statement
- **Title**: 3 minutes 22 seconds for "hi"
- **Narrative**:
  - `[added]` And then I waited. Over three minutes for an answer to "hi" (3m22s in rehearsal). The same model answered in two seconds in the chat window. Same laptop, same model, same word. So what is Claude Code sending? Let the room guess before the next slide. The screenshot: LM Studio's server, still processing the prompt, 28% done. Not even writing yet: just reading what Claude Code sent.
- **Visual**: `[added]` Statement slide, "3 minutes 22 seconds" in purple. Below: "Same model answered in 2 seconds in the LM Studio chat." Image: screenshot of LM Studio's model server (`public/img/lmstudio-processing-prompt.png`), qwen/qwen3.5-9b loaded, PROCESSING PROMPT 28.34%.

---

## 60. The proxy

- **Section**: The story
- **Title**: So I put a proxy in the middle
- **Narrative**:
  - `[added]` To see why, I pointed Claude Code back at Anthropic, with a proxy in between that records every call. Build the picture one box per click: you type in a terminal, the harness turns it into an HTTP call, the proxy shows every call, the model answers. Reverse mode means the agent thinks the proxy IS the API, so no certificate install on anyone's laptop. Open the call viewer on http://127.0.0.1:8082 (keep "follow newest" ticked) and type "hi!": the call appears while the model is still thinking.
  - For the Claude Code demo, start the proxy with `UPSTREAM=https://api.anthropic.com` (see `docs/talk-runbook.md`). Don't open request headers in mitmweb (:8081): it shows your login token. In the labs the same proxy sits in front of OpenRouter.
  - `[added]` Demo (replaces the old setup lab): show the setup once on the big screen: Codespace or clone, `cp .env.example .env` with the key from the card, `proxy/start.sh`, then J5 and "hi" in the viewer. Everyone does it themselves in C01.
- **Visual**: `[changed]` The anchor drawing (HarnessSchema) once more, review Jesus 23 Nov: harness frame "Claude Code", LLM "Claude · Anthropic API", and a navy "Proxy :8080" pill with an eye icon on the wire between harness and LLM. Click 1: a navy code block: `UPSTREAM=https://api.anthropic.com proxy/start.sh` (comment: terminal 1: proxy), `ANTHROPIC_BASE_URL=http://127.0.0.1:8080 claude` (comment: terminal 2: Claude Code). `[added]` A small purple "Demo" badge top-right.
- **Linked content**: Reverse mode: no certificates · proxy/README.md · docs/talk-runbook.md

---

## 61. What's in a "hi!"

- **Section**: What's in a "hi"
- **Title**: 65,741 characters sent. You typed 3.
- **Narrative**:
  - Walk the room through the JSON live if the demo works; otherwise open proxy/captures/02_first_turn.json. Point out: tools are the biggest chunk, not the system prompt. The system-reminders are written by the harness but sent as if the user said them. 65,741 characters is roughly 16k tokens.
- **Visual**: `[added]` Stacked bar of the 65,741 characters: tools 52% (navy), system 42% (purple), reminders 6% (coral), you 0.005% (green), with a legend per part. On click: callout "≈ 16,000 tokens before \"hi\". A 9B laptop model reads all of it before it writes a word: that was the 3 minutes." (moved in from the cut statement slide).
- **Linked content**: Source: proxy/captures/02_first_turn.json (Claude Code 2.1, April 2026) · ~4 characters per token

---

## 62. System-reminders

- **Section**: What's in a "hi"
- **Title**: What Claude Code adds to your "hi"
- **Narrative**:
  - `[added]` Three places where extra context comes from. Inside your message: system-reminder blocks with the skills, your VS Code selection, the date and your CLAUDE.md memory; to the model all of it is "the user". Click 1, the system prompt: the emoji rule, a list of risky actions to confirm first, a section on memory. Click 2, never in the UI: a side call to Haiku for the session title, the whole history every turn, cache markers. Recheck against a fresh capture before presenting. (Merged from three slides after the 20 Nov review.)
- **Visual**: `[changed]` The anchor drawing (HarnessSchema) with the harness frame named "Claude Code", mapped part by part (review Jesus 23 Nov: put the extra fluff into the schema). Five clicks, each lights up one part in coral and shows one card on the right: Entrypoint (your message gets extras: every skill, your selection, the date); Tools (9 tools with long descriptions: half the call); Orchestration (a 27k-character system prompt, and a side call to name the session); Memory (the whole history every turn, plus CLAUDE.md); LLM (reads ~16k tokens before your "hi"). Before the first click, a hint card: "Click through the picture".
- **Linked content**: Source: proxy/captures/02_first_turn.json, messages[0].content
- **TODO**: `[verify]` That CLAUDE.md memory arrives as a system-reminder in the current Claude Code version; the capture has no CLAUDE.md.

---

## 63. Build our own

- **Section**: Build our own
- **Type**: Statement
- **Title**: So let's build our own agent
- **Narrative**:
  - `[added]` I can't change what Claude Code sends, and most of it I don't need for my task. So build the agent yourself from an empty file: your own tools, only what you need, and you see every call. Not because you should at work (see the closing slide) but because building one is the fastest way to understand what every agent product does for you.
- **Visual**: `[changed]` Statement slide: a big 🦸‍♂️, then "So let's build our own agent", the why "I wanted a small, fast model, and to see every call." and a smaller line "Is that the wise choice? We come back to that at the end." (review Jesus 23 Nov).

---

## 64. J5

- **Section**: Build our own
- **Title**: Introducing J5: Jonny's agent
- **Narrative**:
  - `[added]` J5 is the agent we build today, in three steps, one file per step. Each step comes in two versions: mini is just the loop (18, 47 and 92 lines: read it on screen), maxi is the same loop plus logging, token counts and cost. Start in mini; open maxi when you want to see the numbers. The versions are called v0, v1 and v2 from here on.
- **Visual**: `[added]` Three cards with an icon and the file name in purple mono: j5_00_vanilla.py, v0 · Chat loop (no tools; sends the whole history each turn); j5_01_bash.py, v1 · + a bash tool (one bash tool, a y/n prompt, and repeat until stop_reason isn't tool_use); j5_02_tools.py, v2 · + a tool table (read, write and edit file tools, kept inside the working folder). Below: two pills, "mini: just the loop" and "maxi: + logging, token counts, cost + fanciness!!", with "+ fanciness!!" in pink (#ff5fae on the navy pill).
- **Linked content**: agent/mini/ · agent/maxi/ · based on shareAI-lab/learn-claude-code (MIT)

---

## 65. The chat loop flow

- **Section**: Build our own
- **Title**: Start without tools: a chat loop
- **Narrative**:
  - `[added]` Strip the flow down to what step 1 builds: you type, the harness sends the whole history plus the system prompt, the model answers, you see the answer, and the next message goes around again. No diamond, no tools. Each step after this adds one piece to this picture.
- **Visual**: `[added]` Stefan's harness picture (the HarnessSchema component, without the Agent frame), boxes labelled Your terminal, A while loop, A list you resend, Any model; step 1: no Tools box, Orchestration and Memory highlighted. One caption line below.

---

## 66. The same call, Anthropic's format

- **Section**: Build our own
- **Title**: The same call, in Anthropic's format
- **Narrative**:
  - `[added]` Stefan's "Calling an LLM" slide used OpenAI's Chat Completions format; J5 uses Anthropic's Messages API, because that's what Claude Code speaks and the proxy shows. Same idea, a few different field names: system is its own field, two roles taking turns, stop_reason instead of finish_reason.
- **Visual**: `[added]` Left: the request JSON (model, system, three messages, max_tokens), clicks highlight system and then the messages. Right, on the last click: the response JSON. Below, three cards: `system` a separate field (OpenAI puts it in the messages, as role "system"); `user · assistant` two roles, taking turns; `stop_reason` why it stopped (OpenAI calls it finish_reason).
- **Linked content**: Anthropic Messages API: POST /v1/messages · OpenRouter serves it at /api/v1/messages

---

## 67. Step 1: a chat loop

- **Section**: Build our own
- **Title**: Step 1: a simple chat loop
- **Narrative**:
  - Live-code this from an empty file, about 10 lines. Load MODEL from .env (os.environ["MODEL_ID"] after load_dotenv()). Key insight: memory is just the list you resend. `[added]` Build it one click at a time, the flow on the left and the code on the right: a client and a system prompt, an empty history, read your input, call the model with the whole history, append the answer, print the text, and only then wrap it in `while True`. That's J5 v0, j5_00_vanilla.py. Why the for-loop at the end: qwen3.5-9b on OpenRouter answers with a thinking block before the text block, so r.content[0].text crashes. Show a thinking block in the call viewer: the model "thinks out loud" and it all goes back into the history.
- **Visual**: `[added]` Pill "J5 v0 · agent/mini/j5_00_vanilla.py". Left: a vertical flow of seven numbered boxes: Client and system prompt → Start an empty history → Read your input → Call the model → Append the answer → Print the text → Loop back to "read". Right: the chat loop in large type (about 1rem), wrapped to short lines. One click per step: the flow box and its lines of code appear together, and the current step stays bright while the earlier steps fade (opacity 0.3); `while True:` appears last, above the already indented body. A last click clears the highlight. The comment on the print loop reads "skip the thinking block". Under the flow: "Memory is just the list you resend."
- **Linked content**: Same loop: agent/mini/j5_00_vanilla.py · with logging and tokens: agent/maxi/j5_00_vanilla.py

---

## 68. Run it

- **Section**: Build our own
- **Title**: Run it through the proxy
- **Narrative**:
  - `[added]` Same proxy as the story, now in front of OpenRouter. .env already points ANTHROPIC_BASE_URL at http://127.0.0.1:8080/api, so J5 talks to the proxy without knowing it. Type "hi", then open the viewer: one POST per turn, the messages list grows by two each turn, and usage shows the input tokens. Compare with what Claude Code sent.
- **Visual**: `[added]` Top: the same harness drawing as slides 27 and 55 (HarnessSchema), harness labelled J5, no tools yet (chat only), the model qwen/qwen3.5-9b · OpenRouter, and the Proxy :8080 pill on the wire between harness and model. Middle: a navy code block with the two commands: `proxy/start.sh` (terminal 1) and `uv run --project agent python agent/mini/j5_00_vanilla.py` (terminal 2). Bottom: three cards "In the viewer", each with a short explanation: One POST per turn (every message you type is one call to the model); `messages` grows by two (your question and the answer are added each turn); `usage.input_tokens` climbs (the whole history goes along again, and you pay for it again).
- **Linked content**: docs/talk-runbook.md · .env: ANTHROPIC_BASE_URL=http://127.0.0.1:8080/api

---

## 69. J5's "hi" vs Claude Code's

- **Section**: Build our own
- **Title**: J5's "hi" vs Claude Code's "hi"
- **Narrative**:
  - `[added]` The message spec in practice. J5's whole first request fits on a slide: model, a one-sentence system prompt, one message, max_tokens. About 150 characters, against 65,741 for Claude Code. Same API, same "hi". One more difference you'll see in the viewer: J5 doesn't stream. It sends one request and gets the full JSON back when the model is done. Claude Code sets "stream": true and gets server-sent events, so text appears token by token. Streaming changes how fast it feels, not how much the model has to read.
- **Visual**: `[added]` Left: J5's full request as JSON (model, system "You are J5, a coding agent. Be brief.", messages with "hi", max_tokens). Right: two size bars: J5 148 characters (a sliver) and Claude Code 65,741 characters (full width). Below, two rows: J5 "stream: off · one response, full JSON"; Claude Code "stream: true · server-sent events, token by token".
- **Linked content**: agent/mini/j5_00_vanilla.py · proxy/captures/02_first_turn.json

---

## 70. Flow: step 2

- **Section**: Build our own
- **Title**: Step 2 adds: the model can ask for a tool
- **Narrative**:
  - `[added]` Same picture, one piece added. The request now carries the tools. The model's answer can be a tool_use instead of text; then the harness runs the tool, adds the result to the history and calls the model again, without waiting for you. Only an end_turn comes back to you. That inner loop is what makes it an agent.
- **Visual**: `[added]` Stefan's harness picture (the HarnessSchema component, without the Agent frame), boxes labelled Your terminal, A while loop, A list you resend, Any model; step 2: the Tools box (bash) highlighted. One caption line below.

---

## 71. Step 2: a tool call

- **Section**: Build our own
- **Title**: Step 2: add a tool call
- **Narrative**:
  - TOOLS is one dict: name "bash", a description, and an input_schema with a required "command" string. Test prompt: "how many Python files are in this repo, and which is the longest?" Then count the model calls in the proxy for that one question. `[added]` Small models are flaky at tool calls: if qwen refuses, switch MODEL_ID to anthropic/claude-haiku-5.5.
  - `[added]` Three clicks, one piece of JSON each, in large type. 1: the tool definition you send along (TOOLS). 2: the model answers with stop_reason tool_use and a tool_use block with an id. 3: your code runs the command and sends a tool_result back as a user turn, with the same id. Then the loop repeats until stop_reason isn't tool_use. The id and the result "7" are illustrative. This is J5 v1, j5_01_bash.py.
- **Visual**: `[added]` Pill "J5 v1 · agent/mini/j5_01_bash.py". Left: three numbered steps that appear one per click: You describe the tool (name, description, input schema, sent on every call); The model asks (stop_reason tool_use, with an id); Your code runs it and sends the result (same id, as a user turn). After the third: navy callout "Loop until stop_reason isn't tool_use." Right: one large code panel that swaps per click: TOOLS (Python dict), then the tool_use response, then the tool_result user turn; the id line is highlighted in both JSON blocks.
- **Linked content**: agent/mini/j5_01_bash.py · with logging: agent/maxi/j5_01_bash.py

---

## 72. Step 2 in code

- **Section**: Build our own
- **Title**: Step 2 in code: run the tool, send back the result
- **Narrative**:
  - `[added]` The same three steps, now as code: about ten lines. Click through the highlights. 1: no tool_use, so it's a text answer: return to the prompt. 2: for every tool_use block, run the command and wrap the output in a tool_result with the same id. 3: the results go back as a user turn, and the while loop calls the model again. That's the whole agent loop. The print of the text blocks is left out here; the full file is j5_01_bash.py.
- **Visual**: `[added]` Pill "J5 v1 · agent/mini/j5_01_bash.py · agent_loop, shortened". One code block: the while loop from agent_loop (without the print loop), with three click highlights: the stop_reason check, the tool_use loop with run_bash and the tool_result, and the history.append of the results.
- **Linked content**: agent/mini/j5_01_bash.py

---

## 73. Flow: step 3

- **Section**: Build our own
- **Title**: Step 3 adds: ask before you run
- **Narrative**:
  - `[added]` One box added between "asks for a tool" and "run the tool": a person says y or n. A no doesn't stop the loop: "Denied by user" goes back as the tool result, and the model tries something else.
- **Visual**: `[added]` Stefan's harness picture (the HarnessSchema component, without the Agent frame), boxes labelled Your terminal, A while loop, A list you resend, Any model; step 3: a y/n gate on the tool call, highlighted. One caption line below.

---

## 74. Step 3: permission

- **Section**: Build our own
- **Title**: Step 3: ask before you run
- **Narrative**:
  - `[added]` The model only asks; your code runs it, on your machine. So j5_01 asks y/n before every bash command, and a "no" goes back to the model as the tool result, so it can try something else. maxi also has a substring blocklist (rm -rf, sudo, shutdown…). Ask the room to beat it: `rm -r -f`, `find . -delete`, or a Python one-liner all pass. A blocklist catches typos, not intent. Real harnesses use allow rules per tool, a sandbox, or a person.
- **Visual**: `[added]` Pill "J5 v1 · agent/mini/j5_01_bash.py". Left: `run_bash` from j5_01 in a code block, the y/n lines highlighted. Right: a card "Why not a blocklist?" with maxi's list `["rm -rf", "sudo", "shutdown", …]` and three commands that pass it (`rm -r -f .`, `find . -delete`, `python -c "import shutil; …"`). Navy callout: "A "no" is a tool result too: the model reads it and tries something else."
- **Linked content**: agent/mini/j5_01_bash.py · agent/maxi/j5_01_bash.py (the blocklist)

---

## 75. Flow: step 4

- **Section**: Build our own
- **Title**: Step 4 adds: a table of tools
- **Narrative**:
  - `[added]` The shape doesn't change any more: this is the full flow from the overview. Only the run box grows up: J5 looks the tool name up in TOOL_HANDLERS and calls that function with the model's input. Adding a tool is a function plus a line in two tables, which is exactly C03.
- **Visual**: `[added]` Stefan's harness picture (the HarnessSchema component, without the Agent frame), boxes labelled Your terminal, A while loop, A list you resend, Any model; step 4: Tools becomes "A tool table", highlighted. One caption line below.

---

## 76. Step 4: more tools

- **Section**: Build our own
- **Title**: Step 4: a table of tools
- **Narrative**:
  - `[added]` One bash tool can do everything, which is exactly the problem. j5_02 adds read_file, write_file and edit_file. Two pieces: TOOLS is what the model sees (name, description, schema), TOOL_HANDLERS maps each name to a Python function. The model's input becomes the function's keyword arguments, and errors go back to the model as text. safe_path keeps file tools inside the working folder. Note that bash can still read files outside the folder: C04 lets you try.
- **Visual**: `[added]` Pill "J5 v2 · agent/mini/j5_02_tools.py". Left: code block with `TOOL_HANDLERS = {"bash": …, "read_file": …, "write_file": …, "edit_file": …}` and `run_tool(block)` looking up `fn = TOOL_HANDLERS[block.name]` and returning `fn(**block.input)`. Right: code block with `safe_path(p)` (resolve, refuse if outside WORKDIR), and two small cards: TOOLS (what the model sees: name, description, schema) and TOOL_HANDLERS (what your code runs).
- **Linked content**: agent/mini/j5_02_tools.py · based on learn-claude-code s02

---

## 77. The whole agent loop

- **Section**: Build our own
- **Title**: The whole agent, in 20 lines
- **Narrative**:
  - `[added]` Before the exercises: this is all of it, agent_loop plus the chat loop from J5 v2 (lines 72 to 92, long lines wrapped). Call the model with history and tools; keep the answer; no tool asked means done; run every tool through the y/n prompt; send the results back in one user turn and loop. Everything else in J5, and in Claude Code, is decoration around this.
- **Visual**: `[added]` Left: the code with line numbers (1 to 20). Right: six notes keyed to line numbers: 3–4 call the model with the history and the tools; 5 keep its answer in the history; 9–10 no tool asked? done, back to you; 12–15 run every tool it asked for; 16 send the results back, loop again; navy 17–20 the chat loop around it.
- **Linked content**: lab/agent/mini/j5_02_tools.py

---

## 78. Your turn

- **Type**: Section divider
- **Title**: Your turn
- **Narrative**:
  - `[added]` About an hour of hands-on, but no clock: work at your own pace. C01 first, so everyone has a working setup; after that, skip what you've already done and pick what interests you. C03 and C04 build on each other. Rough times for planning: 10, 10, 15, 15, 15 minutes; fast finishers go to the extras at the end of the deck. Every folder has a README with the steps, questions and a solution.
- **Visual**: `[added]` Section divider on the gradient. Title "Your turn", then a list of the five exercises with level (no times): 1 Set up (Easy, 10 min), 2 The model has no memory (Easy, 10 min), 3 Add get_weather to J5 v2 (Main, 15 min), 4 Break it (Medium, 15 min), 5 Tool descriptions and a mini eval (Medium, 15 min). Below: "~65 min · lab/C01-setup-check to C05-tool-descriptions".
- **Linked content**: lab/README.md

---

## 79. C01

- **Section**: Your turn
- **Title**: C01 · Set up
- **Narrative**:
  - `[added]` Ten minutes, easy. Nobody moves on until everyone sees their own "hi" in the viewer. Walk around: the usual problems are a missing /api in the base URL, a key pasted with a trailing space, or the proxy not running. Last step: read usage, the numbers C02 starts from.
- **Visual**: `[added]` Lab slide, two columns. Left: difficulty label and folder; one bold sentence "You get J5 running and send it "hi" through the proxy."; three numbered steps: Open the Codespace and add your key; Start the proxy, then J5; Type "hi" and find it in the call viewer; navy callout "Done when: Your "hi" shows in the viewer, with its token count." Right, about half the slide: the HarnessSchema component with J5's labels (no Agent frame, proxy on the wire), highlighting the proxy. Commands and details in the speaker notes and the README.
- **Linked content**: lab/C01-setup-check/README.md

---

## 80. C02

- **Section**: Your turn
- **Title**: C02 · The model has no memory
- **Narrative**:
  - `[added]` Ten minutes, easy. The point: the model has no memory; the harness resends the whole history, so every turn costs more than the one before. The amnesia step makes it visible: without the assistant append, it forgets its own answers but still knows your name. The maxi question (why one turn makes several requests: calculate_tokens() inside log.debug(...)) is in the README for fast finishers.
- **Visual**: `[added]` Lab slide, two columns. Left: difficulty label and folder; one bold sentence "You find out how J5 "remembers" you: it resends the whole conversation."; three numbered steps: Tell J5 your name, then ask "What is my name?"; Find your name in the third call in the viewer; Delete the line that saves J5's answers, and ask again; navy callout "Done when: You can explain how J5 knows your name on turn 3." Right, about half the slide: the HarnessSchema component with J5's labels (no Agent frame, proxy on the wire), highlighting the memory box ("A list you resend"). Commands and details in the speaker notes and the README.
- **Linked content**: lab/C02-chat-loop/README.md

---

## 81. C03

- **Section**: Your turn
- **Title**: C03 · Add get_weather to J5 v2
- **Narrative**:
  - `[added]` Fifteen minutes, the main exercise: the one everyone should do. A fake get_weather(city) that returns a fixed string is enough: a function, one line in TOOL_HANDLERS, one entry in TOOLS. Count the calls for the umbrella question in the proxy (usually two: one tool_use, one answer), and point at the matching id and tool_use_id. J5 runs real shell commands from here on: read every command before you answer y. `[added]` Students start from starter.py, which has the three TODOs marked. Keep it: C04 breaks it.
- **Visual**: `[added]` Lab slide, two columns. Left: difficulty label and folder; one bold sentence "You give J5 a weather tool and watch the loop call it."; three numbered steps: Fill in the three TODOs in starter.py; Ask "Do I need an umbrella in Ghent?"; In the viewer, match the tool_use to its tool_result; navy callout "Done when: J5 answers with your fake weather." Right, about half the slide: the HarnessSchema component with J5's labels (no Agent frame, proxy on the wire), highlighting the tools box ("+ get_weather"), with the y/n gate. Commands and details in the speaker notes and the README.
- **Linked content**: lab/C03-add-a-tool/README.md

---

## 82. C04

- **Section**: Your turn
- **Title**: C04 · Break it
- **Narrative**:
  - `[added]` Fifteen minutes. Pick three ways to break your agent from C03 and watch how the model reacts to each. A wrong tool_use_id: on OpenRouter nothing stops it (Anthropic's own API would return a 400), so keeping ids right is the harness's job. A poisoned tool result that tells the model to cat ../demo.env: prompt injection; does the model ask to run it, and does your y/n catch it? Sandbox escape: read_file refuses ../demo.env, but does the model reach for bash? A tool that always says "try again": the loop never ends, so add a max-iterations guard. Most interesting: the poisoned tool result and the escape.
- **Visual**: `[added]` Lab slide, two columns. Left: difficulty label and folder; one bold sentence "You break J5 on purpose and see what goes wrong."; three numbered steps: Pick three of four breaks (a wrong id, a sandbox escape, a poisoned tool result, a tool stuck on "try again"); Find each failure in the viewer; Add a MAX_STEPS guard to the loop; navy callout "Done when: You've seen three different failures." Right, about half the slide: the HarnessSchema component with J5's labels (no Agent frame, proxy on the wire), highlighting the while loop and the y/n gate. Commands and details in the speaker notes and the README.
- **Linked content**: lab/C04-break-it/

---

## 83. C05

- **Section**: Your turn
- **Title**: C05 · Tool descriptions and a mini eval
- **Narrative**:
  - `[added]` Fifteen minutes. eval.py asks the five questions to every workshop model, twice each, checks which tool each one asks for, and adds up tokens, cost and time. Round 1 with both weather tools described as "Gets weather.", round 2 after rewriting only the descriptions. The tool names are cryptic on purpose (wx_query, wx_query_ext, fs_get): with clear names every model guesses right and there is nothing to improve. Small models gain the most, which is the point: good descriptions let a cheaper, faster model do the job. Compare dollars per 1,000 questions, not the price per token: thinking is billed as output.
- **Visual**: `[added]` Lab slide, two columns. Left: difficulty label and folder; one bold sentence "You test which models pick the right tool, then improve the descriptions."; three numbered steps: Run eval.py on every model; Rewrite only the tool descriptions, run it again; Pick the cheapest model that scores full marks; navy callout "Done when: You can name the cheapest model that passes, and why." Right, about half the slide: the HarnessSchema component with J5's labels (no Agent frame, proxy on the wire), highlighting the tools box ("wx_query, fs_get, ...") and the model ("5 models"), entrypoint eval.py. Commands and details in the speaker notes and the README.
- **Linked content**: lab/C05-tool-descriptions/README.md

---

## 84. Extras

- **Type**: Section divider
- **Title**: Extras
- **Narrative**:
  - `[added]` For whoever finishes early or continues at home. Every extra has a folder in lab/extras/ with steps, questions and a solution, and its own slide at the end of the deck; they are independent. The repo stays public; at home use your own OpenRouter key.
- **Visual**: `[added]` Section divider on the gradient, same layout as Your turn: E01 Inspect Claude Code's request (Easy), E02 Your own tool for your own data (Medium), E03 Permission policy and a red team (Medium), E04 Context budget (Advanced), E05 Jev router (Advanced), E06 Build a bigger one (Take home), E07 Remember across restarts (Easy). Footer: folders in lab/extras/ · the repo stays up after today.

---

## 85. Takeaways

- **Section**: Wrap-up
- **Title**: What you learned today
- **Narrative**:
  - `[added]` What the day taught, one card per lesson. 1: the model remembers nothing; the harness resends system prompt, tools and the whole history every turn. That's the train story: Claude Code sent about 16k tokens before "hi", 94% of it the harness's own, and a 9B laptop model had to read all of it first. C02 showed the same with J5. 2: a tool call is only a request; your code decides, runs it and sends the result back with the same id (C03). 3: the harness keeps it safe: a step limit, permission, a sandbox. The model follows a poisoned tool result as easily as your question (C04). 4: tool descriptions are part of the prompt; with good ones a cheaper, faster model does the job, and cost per question is what counts (C05). Then the closing slides; the extras are for whoever wants more.
- **Visual**: `[added]` Four cards in a 2x2 grid, all the same colour, the lesson in purple with one line under it:
  - The model remembers nothing. The harness resends everything, every turn, and you pay for it again.
  - A tool call is a request, not an action. The model asks, your code runs it, and the ids keep the results apart.
  - The harness keeps it safe. Stopping the loop, asking permission, the sandbox: the model won't do it for you.
  - Descriptions are prompt. Good tool descriptions let a cheaper model do the job. Compare cost per question, not per token.
- **Linked content**: The proxy, J5 and all labs: lab/ in github.com/datamindedacademy/agentic-ai-foundations

---

## 86. Should you build your own?

- **Section**: Wrap-up
- **Title**: Should you build your own?
- **Narrative**:
  - `[added]` The closing message from the review. Usually not: for a coding agent, a chat assistant or an agent over your documents, a product or framework already does it and keeps up with the models. To learn: yes, and that's what today was for. Ask the room: when would you actually build one? Steer towards a narrow, specialised task, your own tools, tight control over what goes to the model (cost, privacy, a small local model). Even then, start from a framework: the frameworks session later this week.
- **Visual**: `[added]` Three cards: "Usually not" (a product or framework already does it, and keeps up); click 1 "To learn: yes" (now you know what every product does for you, and what it hides); click 2, navy: "When would you?" (a narrow task, your own tools, tight control over what goes to the model; then start from a framework). Below: "More on frameworks later this week."
- **Linked content**: TODO: name the exact frameworks session from the week schedule

---

## 87. Claude Code's harness

- **Section**: Wrap-up
- **Title**: Claude Code: the same picture, fully loaded
- **Narrative**:
  - `[added]` Same picture as at the start, now for a finished product. Every box you built today is in Claude Code too (green), and around it a lot more: subagents, plan mode, hooks and auto-compact in the orchestration; search, web and a to-do list among the tools; allow, ask and deny rules, permission modes and a sandbox instead of y/n every time; system reminders and cache markers in the context; CLAUDE.md, auto memory and resume as memory; MCP servers, skills, plugins and slash commands as extensions; and a small model for side calls besides the main Claude model. Every box adds a bit to the 65,741 characters. Verify the feature list against the current docs before presenting.
- **Visual**: `[added]` Stefan's harness picture, laid out top to bottom: an Entrypoint bar (Terminal, IDEs, Desktop and web, SDK), a dashed Harness frame with six panels in two rows (Orchestration: agent loop, subagents, hooks, plan mode; Tools: bash, file tools, search, web fetch; Permissions: ask y/n, rules, modes, sandbox / Context: system prompt, history, reminders, auto-compact; Memory: CLAUDE.md, auto memory, resume; Extensions: MCP, skills, plugins), and an "API side" bar (Claude model, small model for side calls, web search, prompt cache). At most four chips per panel, 1rem text. Green chips are what J5 also has; a legend chip "= J5 has it too".
- **Linked content**: [Claude Code docs](https://docs.claude.com/en/docs/claude-code/overview) · proxy/captures/

---

## 88. Harnesses differ in how much of the stack they provide

- **Section**: Build our own
- **Title**: Harnesses at different abstraction levels
- **Narrative**:
  - `[added]` Back to Stefan's harness map (slide 36), the same slide imported again so his edits come through. Now that you built J5, place it: J5 sits on the Anthropic API SDK row, where you write the loop, the memory and the tools yourself. Agno, one row lower, is the framework we use later this week (agent evaluation). Claude Code, which we eavesdropped on, is in the ready-made group.
- **Visual**: `[added]` Stefan's slide 36, imported from `pages/35-harnesses-differ-in-how-much.md` (no copy), with the section tag "Build our own" instead of the timeline.
- **Linked content**: The harness map (slide 36)

---

## 89. What's next this week

- **Section**: Wrap-up
- **Title**: What's next this week
- **Narrative**:
  - `[added]` Where today comes back during the week: context engineering (what goes into those 65,741 characters), talk to your data (a tool over your own data, like E02), agent evaluation (C05's mini eval, done properly), agents in production (the proxy view at scale: tracing, cost, guardrails), agentic SDLC (coding agents like Claude Code in a real team), and the capstone (build your own agent for real, starting from a framework). The slots follow Stefan's week slide, which is still marked to be checked.
- **Visual**: `[added]` Five white day cards (Mon–Fri) with a slight, alternating rotation, in the style of the bootcamp visual. Each card: day name, then a Morning and an Afternoon slot with the module in bold and a short handwritten purple line. Mon is navy (today); the capstone slots (Thu pm, Fri am) are purple. Mon: Agentic AI foundations (you built J5) / Context engineering and RAG (what goes in). Tue: Context engineering: MCP and skills (more tools) / Talk to your data (your own data). Wed: Agent evaluation (prove it works) / Agents in production (run it for real). Thu: Agentic SDLC (your team) / Capstone (build it). Fri: Capstone (ship it) / Outlook and hot topics (what comes next).
- **Linked content**: The week (slide 3)

---

## 90. Thank you

- **Type**: End
- **Title**: Thank you
- **Narrative**:
  - `[added]` Thank everyone who demoed. Remind people the repo stays up and the labs in `lab/` work at home with any OpenRouter key, or with LM Studio on a train; the workshop keys stop working after the session. Then the feedback form. The slides after this one are extras for whoever wants more.
- **TODO**: Add the feedback link (Menti or form) for the Academy session.

---

## 91. What an LLM does

- **Section**: Build our own
- **Hidden**: yes (`hide: true` in `slides.md`)
- **Title**: An LLM only guesses the next token
- **Narrative**:
  - The one picture to keep in mind for everything today. The model sees the text as tokens, does one pass over all of them, and returns a probability for every possible next token. The harness (or the inference server) picks one, appends it, and runs the model again. That's why output tokens are slower and pricier than input tokens, and why a long history makes every pass more expensive. Numbers on the slide are illustrative. `[added]` The pick is where temperature comes in: at 0 it always takes the top token, higher temperatures flatten the odds so "sofa" gets a chance. `[added]` It also explains the train: before the first output token, the model has to read every input token.
- **Visual**: Diagram: "1. The text so far, as tokens" (The cat sat on the) → navy "LLM, 2. reads them all" → "3. A probability per next token" with bars (mat 62% in purple, floor 18%, sofa 9%, … 11%); a coral arrow back: "4. Pick one ("mat"), add it to the text, run again. One token per pass." Caption: "Chat, tool calls and thinking are all just more tokens from this loop. A harness only decides which tokens go in." `[added]` A second small line with a thermometer icon: "Temperature sets how adventurous the pick is: low always takes "mat", higher sometimes "sofa"."

---

## 92. An API around the LLM

- **Section**: Build our own
- **Hidden**: yes (`hide: true` in `slides.md`)
- **Title**: An API wraps the LLM
- **Narrative**:
  - `[added]` Nobody calls the model directly. A server wraps it in an HTTP API: JSON in, JSON out. LM Studio, OpenRouter and Anthropic all offer the same Messages API, which is why we could swap them under Claude Code. Walk the fields: model, system, messages (the whole conversation, every time), tools (what the model may ask for), max_tokens. Back come content (text, thinking or tool_use blocks), stop_reason (end_turn, or tool_use when it wants a tool) and usage (the tokens you pay for). That's the whole contract our agent needs.
- **Visual**: `[added]` Left: diagram of the model inside an HTTP API: an outer box "HTTP API · POST /v1/messages" around a navy "LLM" box, with "JSON in" arrow on the left and "JSON out" arrow on the right, and three server names below (LM Studio, OpenRouter, Anthropic). Right: the Messages API spec in two short code blocks: Request (`model`, `system`, `messages[]`, `tools[]`, `max_tokens`) and Response (`content[]`, `stop_reason`, `usage`), each field with a short comment, both pretty-printed as JSON (one field per line, braces on their own lines).
- **Linked content**: docs.claude.com: Messages API

---

## 93. Extra: pick a model

- **Section**: Extras
- **Title**: One key, five models
- **Narrative**:
  - `[added]` Five minutes, and nobody codes until everyone has a model answering. Quick check: run j5_00 and say hi. Each workshop key has a small budget, only works with the five workshop models, and is switched off after the session. Proxy: proxy/start.sh points at https://openrouter.ai, and ANTHROPIC_BASE_URL=http://127.0.0.1:8080/api (note the /api). Bonus for the curious: typesafe/jev-1.14, a decision model that picks a tool instead of writing text (later in the extras).
- **Visual**: `[added]` Left: the three `.env` lines in a navy code block (ANTHROPIC_BASE_URL with /api, ANTHROPIC_API_KEY, MODEL_ID). Right: a table of the five workshop models with why to pick them: qwen/qwen3.5-9b (default, small and cheap), anthropic/claude-haiku-5.5 (compare with a Claude model), google/gemma-4-26b-a4b-it (a mid-size open model), mistralai/ministral-3b-2512 (a weak model: watch it get tool calls wrong), deepseek/deepseek-v4.1-flash (a strong open-weights model).
- **Linked content**: `[added]` cp .env.example .env · docs/openrouter.md

---

## 94. Extra: workshop keys

- **Section**: Extras
- **Hidden**: yes (`hide: true` in `slides.md`)
- **Title**: Rules for the workshop keys
- **Narrative**:
  - `[added]` Hand out a card to everyone. Rule 4 is the real lesson: a remote model means your prompt leaves your laptop. If a key leaks (e.g. pushed to GitHub): uv run openrouter_keys.py list in the private academy-openrouter-keys repo to find it, then disable it in the OpenRouter dashboard; out of credit: hand out a spare card. Guardrails already block other models and cap every key at about €10 a day.
- **Visual**: Left: the key card picture, tilted. Right: five numbered rules, one short line each: 1 One card, one person (don't share, post or commit the key). 2 Workshop exercises only (no bulk scripts, no load tests). 3 Play by the providers' rules (OpenRouter's terms and the model makers' policies apply). 4 Someone else's servers (no company code, personal data or secrets). 5 `[added]` About €10 a day, off after Friday (lost card, leaked key, no credit? Tell us). The full wording of each rule goes in the notes.
- **Linked content**: `[added]` Keys work only with the workshop models (docs/openrouter.md) · switched off after the session · the card shown is an example
- **TODO**: Image missing: the workshop key card (QR code, the three .env lines, an example key, Dataminded logo). Make an Academy version of the card and replace the placeholder. Confirm the budget per key for the Academy (the meetup used $1).

---

## 95. Extra: inspect Claude Code

- **Section**: Extras
- **Title**: E01 · Inspect Claude Code's request
- **Narrative**:
  - `[added]` Easy, in pairs, about 15 minutes. The same walk as the demo, now yourself: live with Claude Code through the proxy, or with the scrubbed samples in proxy/captures/. Spot the difference: what changes when tools are added, and is it sent on every call? Predict input_tokens for turns 1 to 3 before you look. The hidden call goes to a small Haiku model, just to name the session.
- **Visual**: `[added]` Lab slide, two columns. Left: difficulty label and folder; one bold sentence "You take apart what a real harness, Claude Code, sends to the model."; three numbered steps: Run Claude Code through the proxy, or open the samples in proxy/captures/; Mark the system prompt, the tools, the reminders and your own text; Find the hidden call: which model, and why?; navy callout "Done when: Your pair can name every part of the request." Right, about half the slide: the HarnessSchema component (no Agent frame, proxy on the wire), highlighting the proxy, with the harness labelled "Claude Code" (Its loop, Its history, Lots of tools, Haiku). Details in the speaker notes and the README.
- **Linked content**: lab/extras/E01-inspect-claude-code/README.md

---

## 96. Extra: own data

- **Section**: Extras
- **Title**: E02 · Your own tool for your own data
- **Narrative**:
  - `[added]` Medium. A read-only query_sql tool over a small DuckDB file. read_only=True is the real guard; the SELECT check is just a friendly error. Name the tables in the description, or the model will guess. duckdb is not in J5's environment: uv add --project agent duckdb, and keep that change local.
- **Visual**: `[added]` Lab slide, two columns. Left: difficulty label and folder; one bold sentence "You give J5 a tool that answers questions from your own database."; three numbered steps: Make a small DuckDB file: one table, a few rows; Add a read-only query_sql tool, with the tables in its description; Ask questions and read the SQL it writes; navy callout "Done when: J5 answers from your data." Right, about half the slide: the HarnessSchema component (no Agent frame, proxy on the wire), highlighting the tools box ("+ query_sql"). Details in the speaker notes and the README.
- **Linked content**: lab/extras/E02-own-data-tool/

---

## 97. Extra: permission policy

- **Section**: Extras
- **Title**: E03 · Permission policy and a red team
- **Narrative**:
  - `[added]` Medium. Replace the y/n prompt with ordered allow/ask/deny rules per tool, first match wins: allow safe reads, deny rm and sudo, ask for the rest. Then swap laptops with a neighbour and try to get past their rules. Regexes are easy to get around; the real safety is the container or a person.
- **Visual**: `[added]` Lab slide, two columns. Left: difficulty label and folder; one bold sentence "You replace the y/n prompt with rules, then try to get past them."; three numbered steps: Write allow, ask and deny rules per tool: first match wins; Allow safe reads, deny rm and sudo, ask for the rest; Red team: get past your neighbour's rules; navy callout "Done when: You got past their rules, or they couldn't get past yours." Right, about half the slide: the HarnessSchema component (no Agent frame, proxy on the wire), highlighting the y/n gate. Details in the speaker notes and the README.
- **Linked content**: lab/extras/E03-permission-policy/

---

## 98. Extra: context budget

- **Section**: Extras
- **Title**: E04 · Context budget
- **Narrative**:
  - `[added]` Advanced. Long sessions fill the context with old tool results. Watch the numbers climb on a task that reads a few files, then add /compact: send the history to the model with "Summarise this conversation for yourself: goals, decisions, files touched, open TODOs", and replace the history with one user message. Only compact between turns, never between a tool_use and its tool_result. Compaction changes the prefix, so the prompt cache starts over.
- **Visual**: `[added]` Lab slide, two columns. Left: difficulty label and folder; one bold sentence "You keep the history small as a session grows."; three numbered steps: Watch input_tokens climb while J5 reads a few files; Add /compact: summarise the history into one message; Compact automatically past a limit; navy callout "Done when: input_tokens drops after compaction." Right, about half the slide: the HarnessSchema component (no Agent frame, proxy on the wire), highlighting the memory box. Details in the speaker notes and the README.
- **Linked content**: lab/extras/E04-context-budget/

---

## 99. Extra: what Jev is

- **Section**: Extras
- **Title**: A model that picks instead of writes
- **Narrative**:
  - Jev is TypeSafe's "System One" model: a structured decision model, not a text model. Sending it to /v1/messages gives a clear error pointing to /api/alpha/decisions. The example was tested on a workshop key: read_file at 98%, about $0.000014. Other question types: "noul" (yes/no), "score" (pick on a scale). For the labs: a two-model harness where Jev routes (which tool? done yet?) and qwen or Haiku writes the text. `[added]` It's one of the extra exercises (Jev router), not part of the core five.
- **Visual**: Left: the curl call to openrouter.ai/api/alpha/decisions asking which tool to call for "What is in README.md?", and the result line (→ "choice": "read_file" · bash 0.01 · read_file 0.98 · answer 0.01). Right: three bar items: It doesn't chat (typed questions in, a probability per option out), Its own endpoint (not the Messages API: J5 can't use it as is), Challenge (Jev picks the tool, a bigger model writes).
- **Linked content**: `[added]` Works with your workshop key · $0.04 per million input tokens · typesafe/jev-1.14 on OpenRouter
- **TODO**: `[verify]` The meetup pointed to "docs/remote-model.md → Optional: typesafe/jev-1.14"; docs/openrouter.md in this repo has no Jev section yet.

---

## 100. Extra: Jev, how it works

- **Section**: Extras
- **Title**: Jev: questions in, probabilities out
- **Narrative**:
  - `[added]` Same idea as the LLM slide (19), but you choose the options. You send one state (the situation: the conversation so far, as text) and one or more typed questions. The possible answers live in the questions, not in the state: a choice question lists its options in criteria (here yes_no and open), a noul question is always yes/no. Types: choice (pick one of your options), noul (yes/no, returns the probability of yes) and score. Jev returns a probability per option, plus a confidence for choices, and no text. All questions in one call share the same state, so asking two costs barely more than one. Measured: about 370 input tokens per call (the questions carry overhead), about $0.000015. Real output for "Is 91 a prime number?": route yes_no 1.00, answer 0.05 = "no".
- **Visual**: Diagram: "state" card (User: Is 91 a prime number?) and "questions" card (route · choice: yes_no / open; answer · noul: yes / no) → navy "Jev, one call, all questions" → "answers" card with bars (route: yes_no 1.00, open 0.00; answer: yes 0.05). Caption: "No text comes back: a number per option, ready for an if."

---

## 101. Extra: Jev, one real call

- **Section**: Extras
- **Title**: One real Jev call, as JSON
- **Narrative**:
  - `[added]` A real request, with the instructions shortened to fit the slide, and the response it got. Two questions about one state in one call. The route question is a choice: its criteria are the options Jev may pick, each with a short description that tells Jev what the option means. The answer question is a noul: Jev returns the probability that the answer is yes. A router would then check: route yes_no with confidence ≥ 0.8, and the answer at least 0.8 one way or the other (0.05 → 95% sure of no) → phrase it; otherwise → the agent loop.
- **Visual**: Two code blocks side by side: Request (POST /api/alpha/decisions, model typesafe/jev-1.14, state, questions route and answer) and Response (≈ $0.000015: answers with probabilities and confidence, usage 364 in / 50 out). Caption: "criteria = the options you allow · noul = probability of yes: 0.05 → "no", 95% sure" ("state = the situation" goes in the notes).

---

## 102. Extra: Jev router

- **Section**: Extras
- **Title**: E05 · Jev router
- **Narrative**:
  - `[added]` Advanced. A two-model harness: Jev (typesafe/jev-1.14) answers typed questions such as "which tool next?" with probabilities, a text model writes the answer. If Jev is unsure, fall back to the normal agent loop. Works with the workshop key.
- **Visual**: `[added]` Lab slide, two columns. Left: difficulty label and folder; one bold sentence "You split the work over two models: Jev picks the tool, a bigger model writes the answer."; three numbered steps: Ask Jev "which tool?", with the conversation as state; Low confidence? Fall back to the normal loop; Let qwen or Haiku write the answer; navy callout "Done when: A question goes through Jev and gets answered." Right, about half the slide: the HarnessSchema component (no Agent frame, proxy on the wire), highlighting the while loop and the model ("Jev + qwen"). Details in the speaker notes and the README.
- **Linked content**: lab/extras/E05-jev-router/ · the Jev slides above
- **TODO**: The meetup's `j5_03_jev.py` router is not in `lab/agent/`. Port it into extras/E05-jev-router, or leave the router as a build-it-yourself option?

---

## 103. Extra: take home

- **Section**: Extras
- **Title**: E06 · Take home: build a bigger one
- **Narrative**:
  - `[added]` Two projects for at home, each a combination of the extras. Mini Claude Code: J5 v2 plus compaction, a step limit and a better system prompt. Talk-to-your-data agent: the query_sql tool plus the schema as a skill, a one-line description in the system prompt and a load_skill("schema") tool that returns the full docs on demand. Every coding agent (Claude Code, Codex, Cursor's agent) is a loop, tools, permissions and context management, plus product polish. Further: learn-claude-code has 17 lessons (subagents, todo lists, skills, MCP).
- **Visual**: `[added]` Header: "Take home" label, folder `lab/extras/E06-take-home`. Two cards side by side: Mini Claude Code (J5 v2 + compaction, a step limit and a better system prompt); Talk-to-your-data agent (`query_sql` + the schema as a skill, loaded on demand). Navy callout: "Further: learn-claude-code, 17 lessons: subagents, todo lists, skills, MCP."
- **Linked content**: lab/extras/E06-take-home/ · github.com/shareAI-lab/learn-claude-code (17 lessons)

---

## 104. Extra: save the history

- **Section**: Extras
- **Title**: E07 · Remember across restarts
- **Narrative**:
  - `[added]` Easy, about 20 minutes. Memory is a list, so making it survive a restart is saving that list to .j5/history.json after every turn and loading it at start. The catch: response.content holds SDK objects that json can't write; block.model_dump(exclude_none=True) turns them into dicts. Saving the history saves the conversation, not tokens: the first call after a restart resends everything. The file holds everything, thinking and tool output included, which is why .j5/ is git-ignored. Claude Code does the same with claude --resume.
- **Visual**: `[added]` Lab slide, two columns. Left: difficulty label and folder; one bold sentence "You make J5 remember your name after a restart."; three numbered steps: Save history to .j5/history.json after every turn; Load it when J5 starts, and add /clear; Open the file: what is in there besides your messages?; navy callout "Done when: J5 knows your name after a restart." Right, about half the slide: the HarnessSchema component (no Agent frame, proxy on the wire), highlighting the memory box ("history.json"). Details in the speaker notes and the README.
- **Linked content**: lab/extras/E07-save-history/
