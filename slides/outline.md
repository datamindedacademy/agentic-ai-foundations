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

## 2. Agreements

- **Section**: Introduction
- **Title**: Four agreements make this session work for everyone
- **Narrative**:
  - `[added]` Before we start, four agreements. Ask questions at any moment, because a question in the room usually helps three other people. Share your own experience: most of you already use these tools, and that is where the best discussions come from. Stay present, so we can use the time for the exercises. Keep the examples from client work in this room.
- **Visual**: Four cards in a 2x2 grid, each with an icon: "Ask anytime" (chat icon), "Share your experience" (users icon), "Stay present" (laptop icon), "What is shared here stays here" (lock icon). One line of text per card.
- **TODO**: `[verify]` These four agreements are a first guess by Claude. Check them and replace them with the ones you want to use.

---

## 3. Example 1: Slack shares to Knowledge Hub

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

## 4. Example 2: Atlas

- **Section**: Dataminded examples
- **Title**: Most of Atlas is engineering and user feedback
- **Narrative**:
  - Atlas is an AI assistant we built for a research organisation, to replace their earlier tool Guru. It has to do two things that pull in opposite directions. Users want to find relevant information easily. the organisation wants information to stay as closed as necessary and as open as possible.
  - The solution looks simple on paper. A researcher asks a question in Microsoft Teams. The request passes a gateway with a firewall and reaches the agent. The agent calls retrieval tools, which first check whether the user may see a document and then search indexes that are filled from PTW slides, publications and HR data.
  - The agent is the purple box, one box in the picture. Here we use the word loosely: the purple box is the LLM with its instructions and skills. Later we split the agent into the LLM and the harness around it. Everything around it is engineering: making the system scalable, secure, connected to the data platform, observable and reachable from Microsoft clients. The team's own summary: GenAI is 80% engineering.
  - The second half of the work is users. Two test sessions shaped the product. In January the first session ended with "This is worse than it was in the PoC". We added HR data and improved retrieval and the agent. In March a user said "I'm pleasantly surprised". A plan for testing and a structured way to collect feedback matter as much as the model.
- **Visual**: Three blocks, each on its own click. 1. Two requirement pills side by side: "Users: easily find relevant information" and "Organisation: keep information as closed as necessary, as open as possible". 2. A diagram of the solution, left to right: researcher, Teams chat, gateway with firewall, the agent (purple, the only filled box), retrieval tools, search indexes, ingested data (PTW slides, publications, HR data), with a document access check under the retrieval tools. Legend: purple is the agent, outlined is engineering. 3. Two cards: a big "80%" with "of the work is engineering: scalable, secure, connected to data, observable", and a feedback loop with three steps: January session ("This is worse than it was in the PoC"), improve (add HR data, better retrieval and agent), March session ("I'm pleasantly surprised").
- **Linked content**:
  - Atlas case study, Dataminded Google Slides deck (internal): requirements slide, architecture slide, feedback slides
- **TODO**: `[verify]` that we may show the architecture in a training. The diagram is simplified from the full architecture slide.

---

## 5. How this deck is generated

- **Section**: Dataminded examples
- **Title**: We built this deck with Claude Code, Slidev and a skill
- **Narrative**:
  - We built this deck with Claude Code, Slidev and a skill that holds the workflow. The result is the deck you are looking at: the slides at the bottom are a selection of its own pages, rendered by Slidev.
  - Step 1, the outline. For every slide we write a section in outline.md: the title, what we say, what is on the slide, the sources and open questions. A short meta file holds the course goals. The outline is the source of truth. The rule is plain: change the outline first, never edit the slides on their own.
  - Step 2, Claude Code builds the slides. The project skill academy-slides is the workflow written down: one outline section becomes one Slidev slide, which layouts and components the Dataminded theme offers, and the order of the steps. The writing skills add the rules for action titles, one message per slide and the tone of voice. MCP servers bring the sources: the Knowledge Hub for talks, blogs and courses, and Google Slides for earlier decks. Slidev turns the Markdown into slides with Vue components.
  - Step 3, the review loop. A Python script checks that every outline section appears as one slide, in the same order and with the same title. Playwright takes screenshots of the rendered slides, so we see text that runs into the source line or a layout that breaks. We review slide by slide and give feedback in chat, for example make the title one line, put the cards under each other or swap two columns.
  - What this shows: the agent does the repeatable work, a script checks it, and a person reviews it. Nothing here replaces the review. Facts such as the harness landscape on the later slides still carry a verify marker until we have checked them. The deck carries a disclaimer that AI helped to create it.
- **Visual**: Three cards in a row with an arrow between them, each on its own click, without logos. Card 1 "1. We write an outline": one section per slide with title, narrative, visual and sources, the outline as source of truth. Card 2 "2. Claude Code builds the slides": the skill academy-slides is the workflow, one outline section becomes one Slidev slide in the Dataminded theme, MCP servers bring the sources. Card 3 "3. We review in a loop": a script checks slides against the outline, screenshots show broken layouts, feedback in chat. On the fourth click a row "Tools used" with the logos, because most tools serve several steps: Markdown, Claude Code, Slidev, MCP, Google Slides, Python and Playwright. On the fifth click, under the caption "The result: a selection of the slides, rendered by Slidev", a mosaic of 36 slides of this deck in nine columns and four rows (`img/deck-mosaic.png`). Logos from Simple Icons and Slidev. The mosaic is a screenshot of this deck, rebuild it when the slides change.
- **Linked content**:
  - `[added]` AI Academy repository: `README.md`, `Foundations/outline.md` and the project skill `.claude/skills/academy-slides` (outline format, theme, `check_sync.py`, `contact_sheet.py`)
  - [Slidev](https://sli.dev), the slide framework with the local Dataminded theme in `theme/`

---

## 6. A timeline of AI

- **Section**: Timeline
- **Type**: Section divider
- **Narrative**:
  - From here to the end of the agents part the story is one timeline. A strip at the top of every slide shows where we are. Each milestone solves a problem that the previous one left open, and creates the next problem.
  - The strip grows from slide to slide: milestones we have not reached yet are not shown.
- **Visual**: Subtitle "From the Turing test to agents, one problem and one solution at a time".

---

## 7. The Turing test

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

## 8. The perceptron

- **Section**: Timeline
- **Timeline**: perceptron
- **Title**: The perceptron learned from examples back in 1958
- **Narrative**:
  - 1958: Frank Rosenblatt at Cornell presents the perceptron. The first version was a machine, the Mark I Perceptron, with 400 photocells that learned to recognise simple shapes.
  - The idea is one artificial neuron. Every input is multiplied by a weight, the results are added, and if the sum passes a threshold the output is yes, otherwise no.
  - The learning rule is the new part. Show an example. If the answer is wrong, nudge the weights towards the right answer. Repeat for every example. Nobody writes a rule: the weights are the rule.
  - The press promised a machine that would walk, talk and reproduce itself. In 1969 Minsky and Papert showed that a single perceptron cannot learn something as simple as XOR, and neural networks fell out of fashion.
  - Networks with several layers fix that limit, but they need far more compute and data than existed. The idea waited until 2012 for both: AlexNet, a deep network trained on gaming GPUs, won the ImageNet image competition. 54 years between idea and impact is a pattern we will see again on this timeline.
- **Visual**: Three steps, each on its own click. 1. A neuron diagram from left to right: three inputs x1, x2, x3, each with a weight w1, w2, w3 on its line, a circle with a sum sign and a threshold, and one output "yes / no". 2. A card below: "Learning: wrong answer? Nudge the weights. Repeat for every example." 3. A navy bar: "1958 idea, 2012 AlexNet: it waited for compute and data."
- **Linked content**:
  - `[added]` Rosenblatt, [The perceptron: a probabilistic model for information storage and organization in the brain](https://psycnet.apa.org/record/1959-09865-001) (1958)
  - `[added]` [Perceptron](https://en.wikipedia.org/wiki/Perceptron), Wikipedia: Mark I Perceptron, the 1969 critique
- **TODO**: `[verify]` the 400 photocells and the 54 years (1958 to 2012).

---

## 9. Deep Blue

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

## 10. What enabled machine learning

- **Section**: History
- **Timeline**: boom
- **Title**: The deep learning revolution
- **Narrative**:
  - Most ideas behind neural networks are decades old. They only became practical when three things came together.
  - Compute: GPUs were built for video games, a huge consumer market that kept them cheap. They turned out to be ideal for the parallel maths in neural networks, and Nvidia's CUDA (2007) made them programmable for general computing. GPU compute per dollar doubled roughly every 2.5 years between 2006 and 2021 (Epoch AI). In 2012 AlexNet was trained in five to six days on two Nvidia GTX 580 gaming GPUs.
  - Data: digitisation produced data at a scale never seen before. IDC estimates about 2 zettabytes of data were created worldwide in 2010 and about 64 zettabytes in 2020. Crowdsourcing made labelling affordable: on Amazon Mechanical Turk (launched 2005), about 49,000 workers in 167 countries labelled the 14 million images of ImageNet between 2008 and 2010.
  - Algorithms and tooling: deep networks were hard to train because the signal faded on its way through many layers. Better starting weights (Glorot and Bengio, 2010) and the combination of careful initialisation and momentum (Sutskever, Martens, Dahl and Hinton, ICML 2013) made deep networks trainable, together with ReLU activations and dropout. AlexNet won the 2012 ImageNet competition with a top-5 error of 15.3%, against 26.2% for the runner-up. Google open-sourced TensorFlow in 2015 and Meta released PyTorch in 2016: everyone could build on top of the same tools and published models.
  - The graph (after Andrew Ng): traditional algorithms (logistic regression, SVMs) improve with more data and then level off. Neural networks keep improving, and the bigger the network, the more data it can use. That is why the three ingredients together mattered: big networks need big compute and big data. The graph is a conceptual sketch, not measured data.
- **Visual**: Title "The deep learning revolution". Three-column grid of five cards plus a navy callout, no source line.
  - Cards: 1. Massive datasets (ImageNet chip), 2. GPU acceleration (NVIDIA CUDA logo), 3. Algorithmic refinements (chips ReLU, Dropout, ResNet, GAN, Transformer), 4. Open-source frameworks (TensorFlow and PyTorch logos), 5. Corporate capital (DeepMind logo).
  - Callout: "The tipping point: AlexNet, 2012", 26% to 15.3% top-5 error, two gaming GPUs.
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

## 11. What is machine learning?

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
- **Visual**: The Kaggle Titanic banner at the top right, level with the title. Two full-width cards stacked: exact logic on top, machine learning at the bottom. Click order: 1 the top card with its text, 2 its schema, 3 the bottom card with the table, 4 the inputs → model → output schema, 5 the Input/Model/Output and training schema. Each card has the explanation on the left and the schema on the right, drawn in HTML/CSS in the deck's schema style.
  - Top card "Exact logic: a human writes the rules": left the Python rule and "Every exception needs a new rule."; right Input → Program → Output.
  - Bottom card "Machine learning: the algorithm learns from examples": left the Titanic table (two example passengers) and, below it, a small schema: three input chips ("female (0 or 1)", "age", "fare") → a Model box with the brain icon → "survived (0 or 1)", kept close together. Right: Input → Model → Output, and below it Data → Training → Model (labelled "trained"), the Model box with a purple outline.
  - `[verify]` The diagrams are redrawn after GeeksforGeeks (Traditional Programming vs Machine Learning).
- **Linked content**:
  - `[added]` [Kaggle: Titanic, machine learning from disaster](https://www.kaggle.com/c/titanic)
  - `[added]` [How likely was one to survive on the Titanic?](https://hackernoon.com/how-likely-was-one-to-survive-on-the-titanic), HackerNoon: survival rates by sex and class
  - `[added]` [Traditional Programming vs Machine Learning](https://www.geeksforgeeks.org/machine-learning/traditional-programming-vs-machine-learning/), GeeksforGeeks: source of the two diagrams
  - Aurélien Géron, Hands-On Machine Learning (O'Reilly), figures 1-1 "The traditional approach" and 1-2 "Machine learning approach" (source images in `../images/traditional approach.png` and `../images/machine learning.png`). Also figure 1-3: the model adapts automatically when the data changes.

---

## 12. Machine learning solves new problems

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

## 13. Reinforcement learning and AlphaGo

- **Section**: Timeline
- **Timeline**: boom
- **Title**: AlphaGo taught itself Go and beat the world champion
- **Narrative**:
  - Deep learning needs labelled examples. Many problems have none: nobody can label the best move in Go. Reinforcement learning (RL) works without labels. An agent acts in an environment, gets a reward when it does well and learns by trial and error which actions pay off.
  - Go is the test case. It has more possible positions than atoms in the universe, so the search with expert rules that won chess in 1997 cannot work.
  - DeepMind's AlphaGo first learned from human games, then played millions of games against itself and improved from the results. In March 2016 it beat Lee Sedol, one of the best players ever, 4-1. In game 2 it played move 37, a move no human would play and that experts first took for a mistake.
  - Why it matters here: reinforcement learning returns twice in this story. ChatGPT is tuned with human feedback (RLHF), and reasoning models learn to think with RL on problems that have a checkable answer.
- **Visual**: Left, drawn in HTML/CSS in the schema style: the starting point is the model alone: "Board state" → Model (AlphaGo, with a small neural network icon) → "Next move". Right, also visible from the start: the photo of the match (AlphaGo vs Lee Sedol, DeepMind) with caption. On the first click the reinforcement learning (training) loop appears around the model: the move goes to the Environment (the Go game), which returns the new board and the reward (win or loss) to the model. On the second click two cards (Deep Blue 1997, AlphaGo 2016) and the Move 37 note appear.
- **Linked content**:
  - `[added]` Silver et al., [Mastering the game of Go with deep neural networks and tree search](https://www.nature.com/articles/nature16961) (Nature, 2016)
  - `[added]` [AlphaGo, the movie](https://www.youtube.com/watch?v=WXuK6gekU1Y) (DeepMind, free on YouTube)
  - Photo: [Popular Mechanics](https://www.popularmechanics.com/technology/a19844/googles-alphago-ai-wins-first-round-against-go-champion/) (DeepMind)
- **TODO**: `[verify]` the usage rights of the match photo (DeepMind broadcast still, via Popular Mechanics) before sharing the deck outside Dataminded. The group will share links on reinforcement learning and AlphaGo. `[verify]` the claim about atoms in the universe (about 10^170 positions against about 10^80 atoms).

---

## 14. Intermezzo: vocabulary

- **Section**: Intermezzo
- **Timeline**: boom
- **Title**: Intermezzo: what is part of what
- **Narrative**:
  - Words that are used interchangeably in the news, but mean different things. The diagram shows how they relate.
  - Artificial intelligence (AI): the broad field of making computers do tasks that normally need human intelligence. It includes the rule-based systems from the 1950s to the 1990s, such as expert systems and Deep Blue.
  - Machine learning (ML): AI that learns the rules from examples instead of having them programmed, like the Titanic model. It comes in three flavours.
  - Supervised learning: the examples come with the answer, like the survivors of the Titanic or the labelled cat and dog photos.
  - Unsupervised learning: no answers, the algorithm finds patterns itself, such as customer groups or the word2vec embeddings we see soon.
  - Reinforcement learning: learning from rewards, like AlphaGo.
  - Neural network: layers of simple neurons, like the perceptron, that can be trained in any of these ways. Deep learning means many layers.
  - Generative AI creates new content, such as text, images or code. It is built on neural networks.
- **Visual**: The vocabulary icon `img/vocabulary.png` (book with an A-Z speech bubble) in the top right corner of the slide. Every vocabulary slide in the deck uses this icon, so the audience recognises them. The word "vocabulary" is no longer in the title. Left: nested circles in the style of the Carpentries deep learning introduction (https://carpentries-lab.github.io/deep-learning-intro/instructor/1-introduction), drawn in HTML/CSS in the deck's colours, bottom-aligned: Artificial intelligence (navy) contains Machine learning (purple), which contains Neural network (light purple), which contains Generative AI (white with purple outline). Right: a Term / Meaning table with one row per term, plus three indented rows under machine learning (Supervised, Unsupervised, Reinforcement, with the examples Titanic and cat and dog, customer groups and word2vec, AlphaGo). Builds on clicks: 1 AI, 2 machine learning with its three types, 3 neural network, 4 generative AI; each circle appears together with its table rows.
- **Linked content**:
  - Icon: [Flaticon, icon 8086346](https://www.flaticon.com/free-icon/8086346)
- **TODO**: `[verify]` the Flaticon licence: the free licence requires attribution to the author.

---

## 15. How AI reads text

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

## 16. The problem with recurrent networks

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

## 17. Attention is all you need

- **Section**: Timeline
- **Timeline**: transformer
- **Title**: The transformer lets every word look at every other word
- **Narrative**:
  - 2017: eight researchers at Google publish "Attention Is All You Need" (12 June 2017). The transformer drops the recurrence completely.
  - Self-attention answers problem 1: every word looks at every other word directly, so "sofa" connects straight to "cat", however far apart they are. Positional encodings keep track of word order.
  - It also answers problem 2: all words are processed at the same time, so training runs in parallel on GPUs. The big model trained in about 3.5 days on 8 Nvidia P100 GPUs and beat the state of the art in English-German and English-French translation.
  - More GPUs and more data now simply give a better model. That is the door to scaling.
  - The "T" in GPT stands for transformer. Every major LLM today is built on it, and the paper has over 250,000 citations. The next slide opens the box of such an LLM.
- **Visual**: A dashed label "To be checked" in the header row. The same example sentence as on the previous slide, "The cat sat on the sofa", in the same style. Top, very high level: the input words in boxes along the bottom, one wide box with the brain icon above them (the transformer: all words go in at once, in parallel), and above it the predicted next words in purple (cat, sat, on, the, sofa, "."), joined by arrows. Click 1: below the input words, arcs from "sofa" to the other words, thick for "cat", thinner for "sat" and the rest, with the caption "Every word looks at every other word directly: "sofa" pays most attention to "cat"". Click 2: two compact cards, each with a round icon: "It remembers. "sofa" connects straight to "cat", however far apart they are." and "It is fast. All words at once, trained in parallel on GPUs (3.5 days on 8 GPUs)."
- **Linked content**:
  - `[added]` [Attention Is All You Need](https://en.wikipedia.org/wiki/Attention_Is_All_You_Need), Wikipedia
  - Vaswani et al., [Attention is all you need](https://arxiv.org/abs/1706.03762) (2017)
  - The full transformer architecture diagram: [Wikimedia Commons](https://commons.wikimedia.org/wiki/File:The-Transformer-model-architecture.png) (Yuening Jia, CC BY-SA 3.0), file kept as `img/transformer-architecture.png`.

---

## 18. LLMs are neural networks

- **Section**: The LLM
- **Timeline**: transformer
- **Title**: LLM architecture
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
  - Neural network: an input node per embedding, two hidden layers and an output layer, all connected. Header "Neural network", subtitle "billions of parameters".
  - Next token: an arrow from each output node to a horizontal probability bar: sofa 41%, floor 18%, chair 12%, bed 9%, table 7%, other 13%. "sofa" and its output node highlighted in purple.
  - A dashed purple loop from the probabilities back to the tokens: "add “sofa” to the text and predict the next token".
- **Linked content**:
  - [PXL deck "Agentic AI in Production", slide 12](https://docs.google.com/presentation/d/16OnOb5z-AYa88YFkt09z9he3psj45-l61xJ3wVDB-AA/edit?slide=id.g3db9eacba3a_0_513#slide=id.g3db9eacba3a_0_513)
  - `[added]` [OpenAI Tokenizer](https://platform.openai.com/tokenizer): try tokenizing text live
  - `[added]` [Intro to Large Language Models](https://www.youtube.com/watch?v=zjkBMFhNj_g) (Andrej Karpathy)

---

## 19. Pre-training and limitations

- **Section**: The LLM
- **Timeline**: gpt3
- **Title**: Training LLMs
- **Narrative**:
  - Pre-training is a guessing game. Hide the next word of a text, let the model guess it, and nudge its parameters when it is wrong, like the perceptron nudged its weights. Repeat that over a chunk of the internet, trillions of times. For Llama 2 70B: about 10TB of text (millions of books), 6,000 GPUs for 12 days, about $2M and 1e24 FLOPS, resulting in a parameters file of about 140GB. That file is the model itself, not a copy of the text.
  - After pre-training, the model is fine-tuned with human feedback (RLHF) to become a helpful assistant: people rank its answers, and the model is rewarded for the answers they prefer.
  - The result is powerful but far from perfect:
    - Frozen: the model only knows what was in the training data, up to a cut-off date.
    - Generic: it doesn't have the company's own data.
    - Text only: it produces text, it doesn't DO anything.
  - The rest of the session shows how agents work around these limits: RAG (look up the right passages first, paste them into the prompt, and let the model answer from them) and tools for fresh and own data, tools for actions.
- **Visual**: No source line. The upper part (the pre-training image with its numbers) and the lower part (the three cards) appear one after the other. Top: the pre-training image `img/llm-pretraining.png` (chunk of the internet → data centre → parameters.zip) with its captions (~10TB of text; 6,000 GPUs for 12 days, ~$2M, ~1e24 FLOPS; ~140GB file) and a small note "Training task: guess the next word. Numbers for Llama 2 70B". Below: three cards with icons: Frozen (knowledge stops at the training cut-off), Generic (no access to the company's own data), Text only (produces text, takes no action). Combines PXL deck slides 13 and 15.
- **Linked content**:
  - [PXL deck "Agentic AI in Production", slides 13 and 15](https://docs.google.com/presentation/d/16OnOb5z-AYa88YFkt09z9he3psj45-l61xJ3wVDB-AA/edit?slide=id.g3db9eacba3a_0_519#slide=id.g3db9eacba3a_0_519)
  - [Intro to Large Language Models](https://www.youtube.com/watch?v=zjkBMFhNj_g) (Andrej Karpathy)

---

## 20. The service that shook the world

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

## 21. A rollercoaster ride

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

## 22. Calling an LLM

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
- **Visual**: No source line. The blocks appear one after the other: the request, the response, then the parameter table. Left: a code block with an example request to `POST /v1/chat/completions` (OpenAI Chat Completions format) asking for a one-line slogan for a bakery, with `model`, `messages` (one user message), `temperature`, `max_completion_tokens`, `stop`, `n` and `stream`, and below it a short response with the generated text, `finish_reason` and `usage`. Right: a compact table explaining each parameter in one line.
- **Linked content**:
  - `[added]` [OpenAI Chat Completions API reference](https://platform.openai.com/docs/api-reference/chat/create)
  - `[added]` [OpenAI compatibility in the Gemini API](https://ai.google.dev/gemini-api/docs/openai), example of another provider accepting the same format

---

## 23. Chatbot: an LLM in a loop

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
- **Visual**: A simple conversation that the model can answer from its own knowledge (user Sofie, avatar `avatars/person-6.png`) as four rows stacked under each other. Each row appears on its own click and shows a chat message on the left and, at the same time, the matching API request (→) or response (←) on the right, in the OpenAI Chat Completions format of the calling-an-LLM slide but without the extra parameters (only `model` and `messages`, one message per line):
  1. Sofie: "What is a data product?" → request: system message ("You are a helpful assistant.") + user message (highlighted as new).
  2. Bot: "A dataset with a clear owner, documentation and quality guarantees." ← response: the assistant message (highlighted) and usage (prompt_tokens 18, completion_tokens 20).
  3. Sofie: "Give an example for a webshop." → request: system, user Q1 and assistant A1 in grey (resent), user Q2 highlighted as new.
  4. Bot: "An orders data product: all webshop orders in one table, refreshed daily and owned by the sales team." ← response: the assistant message (highlighted) and usage (prompt_tokens 47, completion_tokens 23).
  - New messages are highlighted, resent messages are grey. No legend.
  - On a last click, a compact strip under the four rows shows who talks to whom: Sofie ⇄ The application (keeps the history, builds the request) ⇄ LLM API (stateless). The person never talks to the model directly: there is an application in between.

---

## 24. The building blocks of a chatbot

- **Section**: From LLM to agent
- **Timeline**: chatgpt
- **Title**: Components of a chatbot
- **Narrative**:
  - Every AI application has the same three building blocks. The entry point is where the user asks the question: a chat window, a Slack bot, a button in a product or an API. The LLM is the model behind an API, and it is stateless (see calling an LLM). In between sits the orchestration: the application code that receives the question, builds the message list, calls the model and passes the answer back.
  - The orchestration is also where the conversation lives. As on the previous slide, the context grows every turn: the system prompt, every question and every answer. After turn 3 the list already holds six messages, and all of them go to the LLM again with the next question.
  - After every turn the orchestration stores that message list in memory, for example a database, with one record per session. That stored context is the memory of the conversation.
  - Because of that, a session can be resumed later. When a user reopens an old chat in ChatGPT or Claude, the application loads the stored messages, adds the new question and sends everything to the model again. The model itself never remembered anything.
  - When the context grows too long for the context window, the orchestration has to trim it or summarise the oldest turns. This is short-term memory for one session.
  - This one cannot act yet; tools come on the next two slides.
  - The next slides add the other building blocks of the schema: tools and internal knowledge.
- **Visual**: No source line. The parts appear one after the other: first the entrypoint, then the orchestration with the memory, then the LLM, then the card "The context grows every turn", and last the card "Resume a session". Two columns.
  - Left: the schema as boxes with a thick outline, each with a Phosphor icon in purple and its name below, in the same style as the other schemas (Entrypoint: chat bubble, Orchestration: flow arrow, Memory: database, LLM: brain; the LLM box has a purple outline). Arrows: Entrypoint ⇄ Orchestration ("question", "answer"), Orchestration ⇄ LLM ("full context", "answer"), and below the orchestration Orchestration ⇄ Memory ("store", "load").
  - Right: a panel "The context grows every turn" with three stacks of message chips (system, user, assistant) for turn 1 (2 messages), turn 2 (4) and turn 3 (6), and the line "After every turn the orchestration stores the full list in memory, one record per session." Below, a second panel in the same style, with an icon: "Resume a session: load the stored context from memory, add the new question and send it all to the LLM again."
- **Linked content**:
  - [PXL deck "Agentic AI in Production", "Enterprise Agentic AI is more than just the LLM"](https://docs.google.com/presentation/d/16OnOb5z-AYa88YFkt09z9he3psj45-l61xJ3wVDB-AA/edit?slide=id.g3dbd90609e5_1_16#slide=id.g3dbd90609e5_1_16): the full schema with internal knowledge, memory and monitoring

---

## 25. A chatbot with a tool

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
- **Visual**: No source line. Four rows stacked under each other, each on its own click, in the same layout as the chatbot slide: a step on the left and the matching API request (→) or response (←) on the right, in the OpenAI Chat Completions format (only `model`, `tools` and `messages`):
  1. Sofie (avatar `avatars/person-6.png`): "What was net revenue per region last quarter, compared to target?" → request with a `tools` list (one function `run_sql`, highlighted), the system message ("You answer questions about sales data.") and her question (highlighted).
  2. Dashed step "LLM, not shown to Sofie: asks to run the tool run_sql with a query." ← response with `tool_calls` (id `call_1`, function `run_sql`, query `SELECT region, SUM(revenue), MAX(target) FROM sales WHERE quarter = '2026-Q3' GROUP BY region`) and `finish_reason: tool_calls`.
  3. Dashed step "Harness, not shown to Sofie: runs the query and sends back the result", with a mini table (Benelux 4.2 / 4.1, France 2.4 / 2.7) → request with the system message, her question and the tool call in grey (resent) and a new `tool` message with the result (highlighted).
  4. Chatbot: "Q3 net revenue: Benelux €4.2M (102% of target), France €2.4M (89%)." ← response with the assistant message (highlighted) and `finish_reason: stop`.
- **Linked content**:
  - `[added]` [OpenAI function calling guide](https://platform.openai.com/docs/guides/function-calling): the tool call and tool message format
  - TTYD outline, slide 5 (Data Consumer): Sofie's question

---

## 26. Tools in the schema

- **Section**: From LLM to agent
- **Timeline**: tools
- **Title**: Harness and agent
- **Narrative**:
  - The same schema as the components slide, with one new building block on top: tools.
  - The orchestration now sends the model not only the context but also the list of available tools. The model answers with text or with a tool call. On a tool call, the orchestration runs the tool and sends the result back to the model, exactly as on the previous slide.
  - Tools are part of the harness: the harness decides which tools exist, runs them and checks what is allowed.
  - The orchestration together with its tools and memory is the harness: the code around the model. Harness plus LLM is the agent: an LLM that keeps calling tools in a loop, deciding the next step itself, until it decides the job is done. On the slide the Harness box appears on the first click, the Agent box on the second.
  - Tools give the agent eyes and hands. Eyes to read the world: query a database, search the web, read files. Hands to change it: send an email, update a record, create a ticket, run code.
  - That is what makes an agent agentic: it no longer only talks about the world, it looks things up and acts in it. The next slides show the loop this creates and how tools are connected in a standard way (MCP).
- **Visual**: No source line. Two columns.
  - Left: the schema of the components slide with the same icon boxes (entrypoint, orchestration, memory, LLM) and the new Tools box (wrench icon) on top of the orchestration. Arrows: Entrypoint ⇄ Orchestration ("question", "answer"), Tools ⇄ Orchestration ("call", "result"), Orchestration ⇄ Memory ("store", "load"), Orchestration ⇄ LLM ("context + tools", "answer or tool call"). The dashed groups "Harness" (tools, orchestration, memory) and "Agent" (harness + LLM) appear one by one: Harness on the first click, Agent on the second.
  - Right: three stacked panels, each on its own click after the Agent frame: "Eyes: read the world. Query a database, search the web, read files and documents." "Hands: change the world. Send an email, update a CRM record, create a ticket, run code." A navy panel: "Tools make the agent agentic: it no longer only talks, it looks things up and acts."
- **Linked content**:
  - [PXL deck "Agentic AI in Production", "Enterprise Agentic AI is more than just the LLM"](https://docs.google.com/presentation/d/16OnOb5z-AYa88YFkt09z9he3psj45-l61xJ3wVDB-AA/edit?slide=id.g3dbd90609e5_1_16#slide=id.g3dbd90609e5_1_16): the full schema

---

## 27. The agent loop

- **Section**: From LLM to agent
- **Timeline**: tools
- **Title**: Agentic flow
- **Narrative**:
  - Everything from the previous slides comes together in one sequence of requests and responses, shown with an example.
  - The user asks: "How many orders did we have yesterday?" The server sends the LLM a request with the context and the list of tools (harness and agent).
  - The LLM responds with a tool call, run_sql, instead of an answer. The server runs the query, gets 1284 and adds the result to the context.
  - The server sends a second request with the whole context, including the result. This time the LLM responds in text and the harness passes the answer to the user. The loop repeats until the LLM answers in text; coding agents easily run dozens of passes in one turn.
  - Every pass is a full LLM call with the whole context, so cost and time grow with every tool call. That is why harnesses limit the number of steps, summarise long contexts and ask for approval before risky tools. Around this loop sits the session: context is loaded from and stored in memory (slide 24).
- **Visual**: No source line. One sequence diagram (inline SVG) with four lifelines: User, Server, Tool, LLM. No boxes: curly braces above the lifelines group them. A navy brace "Harness" spans Server and Tool, a navy brace "Agent" spans the Harness and the LLM. Everything appears step by step (v-click): first each of the eight arrows in order, then at the end a vertical purple brace "Agent loop" on the right that spans the request, tool call, result and final response arrows (the repeating part), then the Harness brace and finally the Agent brace. All request and response arrows share one style (solid navy). Example: User → Server "How many orders did we have yesterday?"; Server → LLM "Request: context + tools"; LLM → Server "Response: tool call" run_sql("SELECT count(*) FROM orders …"); Server → Tool "Run the tool"; Tool → Server "Result: 1284"; Server → LLM "Request: context + tool result"; LLM → Server "Response: text" "We had 1,284 orders yesterday."; Server → User "Answer to the user".
- **Linked content**:
  - `[added]` [How tool use works](https://platform.claude.com/docs/en/agents-and-tools/tool-use/how-tool-use-works), Claude docs: the agentic loop

---

## 28. Types of tools

- **Section**: From LLM to agent
- **Timeline**: tools
- **Title**: Tool types
- **Narrative**:
  - Built-in tools come with the model or the harness. Anthropic, for example, publishes bash, a text editor, web search, web fetch, code execution, tool search, a memory tool and computer use. Some run on Anthropic's servers (web search, web fetch, code execution, tool search): the result comes back in the same response. Others run in the application (bash, text editor, memory, computer use): Anthropic defines the schema and trains the model on it, the application executes the call.
  - Tool search matters once an agent has many tools: instead of putting thousands of tool descriptions in the context, the agent searches for the right one and loads only that.
  - Custom tools are own code: a Python function, an internal API. The tool definition is a name, a description and an input schema. Frameworks such as Pydantic AI generate that definition from the function: name, docstring and type hints. The description is what the model reads to decide when to call the tool, so it deserves the same care as a prompt.
  - Tools from vendors are built and maintained by the company behind the target system: GitHub, Atlassian, Notion, Databricks, Snowflake and hundreds more. Connect once, and the vendor keeps the tools in line with its own product.
  - Vendor tools run with the access of the connected user. Anthropic's docs warn to connect only to parties that are trusted and to review their security practices first.
- **Visual**: No source line. The three panels appear one after the other. Three panels side by side.
  - Built-in tools: "Ready-made by the model provider or the harness. The model is trained to use them well." List: bash (run shell commands), text editor (read and edit files), web search (search with cited sources), web fetch (read a web page or PDF), code execution (run Python in a sandbox), tool search (find the right tool among thousands), memory (save notes across sessions), computer use (click and type on a screen).
  - Custom tools: "Own code, described with a name, a description and an input schema." A code block with a Python function `run_sql(query)` decorated with `@tool` and a docstring, and "The framework turns the function name, the docstring and the type hints into the tool description the model sees."
  - Tools from vendors (building icon): "Built and maintained by the company behind the target system. Connect once; the vendor keeps the tools up to date." Logo chips (in colour): GitHub, Atlassian, Notion, Databricks, Snowflake. Muted: "Only connect tools from parties that are trusted: they run with the user's access."
- **Linked content**:
  - `[added]` [Tool use with Claude](https://platform.claude.com/docs/en/agents-and-tools/tool-use/overview): built-in client and server tools
  - `[added]` [Remote MCP servers](https://platform.claude.com/docs/en/agents-and-tools/remote-mcp-servers): tools maintained by vendors
  - Logos: [Lobe Icons](https://github.com/lobehub/lobe-icons) (MIT) and [Simple Icons](https://simpleicons.org/) (CC0). The logos are trademarks of their companies.
- **TODO**: `[verify]` the list of companies that offer official tools for agents.

---

## 29. Reasoning models

- **Section**: Timeline
- **Timeline**: reasoning
- **Title**: Reasoning models think before they answer
- **Narrative**:
  - A classic test: a bat and a ball cost $1.10 together, and the bat costs $1 more than the ball. How much is the ball? The intuitive answer, 10 cents, is wrong: then the total would be $1.20. The right answer is 5 cents. A model that answers straight away makes the same mistake as many people.
  - Step 1, chain of thought (2022). Researchers at Google found that a model answers harder questions better if the prompt asks it to write out the steps first ("let's think step by step") or shows an example with steps. The model writes its steps in the answer, one token at a time, and every step becomes input for the next. The model is the same, the prompt does the work. This is also called chaining the thoughts.
  - Step 2, reasoning models (2024). OpenAI's o1 (September 2024) and DeepSeek's R1 (January 2025) are trained to do this by themselves. After pre-training, the model gets reinforcement learning on problems with a checkable answer, such as maths and code (the same idea as AlphaGo, earlier on the timeline). When the final answer is right, the way of thinking that led to it is rewarded. The model learns to break problems down, check its work and backtrack. It writes a long chain of hidden thinking tokens before the answer. The user sees a summary or nothing.
  - The difference in one line: with chain of thought the user asks for the steps, a reasoning model has learned to take them.
  - More thinking gives better answers on hard problems: performance grows with the compute spent at answer time, not only during training. The reasoning_effort parameter of the API sets how much (none, minimal, low, medium, high, xhigh or max; Anthropic and Google offer the same under other names `[verify]`). Not every model supports every value.
  - The price: thinking tokens are billed as output and take time. A reasoning answer can take seconds to minutes and cost many times more than a direct answer.
  - Use it for maths and logic, code and debugging, planning, long or conflicting documents and agents choosing their next step. Skip it for lookups, classification, extraction, translation and fast high-volume tasks, where it does not help and models can overthink.
- **Visual**: No source line. A dashed label "To be checked" in the header row. The bat-and-ball question ("A bat and a ball cost $1.10. The bat costs $1 more than the ball. How much is the ball?") answered three times as three rows, each on its own click:
  - Direct answer: question → "$0.10", marked wrong.
  - Chain of thought (2022): question + "Think step by step." → the visible steps ("ball = x, bat = x + 1, 2x + 1 = 1.10, x = 0.05") → "$0.05", marked right. Label "The prompt asks for the steps".
  - Reasoning model (2024): question → a muted, monospace box of hidden thinking tokens, longer than the steps above ("ball = x, bat = x + 1 · 2x + 1 = 1.10 · x = 0.05 · check: 0.05 + 1.05 = 1.10 ✓") → "$0.05", marked right. Label "Trained with reinforcement learning to think by itself".
  - Bottom, on one click, a navy statement: "More thinking at answer time gives better answers, and costs time and output tokens."
- **Linked content**:
  - `[added]` Wei et al., [Chain-of-Thought Prompting Elicits Reasoning in Large Language Models](https://arxiv.org/abs/2201.11903) (2022)
  - `[added]` [Learning to reason with LLMs](https://openai.com/index/learning-to-reason-with-llms/), OpenAI (September 2024): o1, reinforcement learning and test-time compute
  - `[added]` [DeepSeek-R1: Incentivizing Reasoning Capability in LLMs via Reinforcement Learning](https://arxiv.org/abs/2501.12948) (January 2025)
  - `[added]` Frederick, "Cognitive Reflection and Decision Making" (2005): the bat-and-ball question
- **TODO**: The group will share resources on reasoning models. `[verify]` that "chaining" in the review notes means chain of thought; if prompt chaining (several calls in a row) was meant, add it as a row.

---

## 30. MCP servers

- **Section**: Timeline
- **Timeline**: mcp
- **Title**: MCP lets a vendor build the interface once for every agent
- **Narrative**:
  - The problem: every system has its own interface, with REST endpoints, SDKs, authentication and pagination, and it changes with every release. Without a standard every agent builds and maintains an integration with every system: agents times systems.
  - The vendor knows the system best. Ideally the vendor builds the interface once and keeps it in line with its own product.
  - The Model Context Protocol (MCP) is the open standard for that. Anthropic introduced it in November 2024; Claude, ChatGPT, VS Code, Cursor and many others support it. Each system builds one server, each agent one client: agents plus systems instead of agents times systems.
  - Example: GitHub, Atlassian, Notion, Databricks and Snowflake run MCP servers for their own platforms. When Databricks changes its platform, Databricks updates the server and every agent benefits. The agent only sees tools with a name, a description and an input schema, as on the tools slides.
  - Caveat: every connected tool costs tokens in the context, and MCP tools run with the access of the connected user. Connect few, trusted servers.
- **Visual**: No source line. Two diagrams side by side, each on its own click. "Without MCP: agents × systems": three agents, three systems, nine grey lines. "With MCP: agents + systems": three agents, a purple MCP block in the middle, three systems, six lines. Below, on one click, a row of vendor chips with logos (GitHub, Atlassian, Notion, Databricks, Snowflake) under the line "Vendors build the server once". At the bottom a muted line: "Connect only trusted servers: their tools run with the user's access."
- **Linked content**:
  - `[added]` [What is the Model Context Protocol?](https://modelcontextprotocol.io/docs/getting-started/intro) and [Architecture overview](https://modelcontextprotocol.io/docs/learn/architecture), modelcontextprotocol.io
  - `[added]` [Databricks: MCP](https://docs.databricks.com/aws/en/generative-ai/mcp/), docs.databricks.com: managed MCP servers
  - `[added]` [TechEx: MCP 101](https://hub.knowledge.dataminded.com/publications/techex/) (Jonny Daenen, Pierre Crochelet)
- **TODO**: `[verify]` the list of companies with an official remote MCP server. The primitives (tools, resources, prompts), the bash plus CLI alternative and the request flow with Databricks were removed after the review: too technical for a first session.

---

## 31. Workflows and agents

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

## 32. Context engineering

- **Section**: Timeline
- **Timeline**: context
- **Title**: Context engineering decides what the agent sees
- **Narrative**:
  - The LLM inside an agent has three limits. Limited attention: the fuller the context window, the worse the answers, even when the right information is in there. Performance drops by 13.9% to 85% as the context grows, and the optimal range sits well below the maximum window (Du et al.). Frozen: it only knows its training data, up to a cut-off date. Generic: it knows nothing about the company's own data.
  - So what goes into the context is decisive: not too little, or the agent guesses, and not too much, or its attention degrades. Prompt engineering is wording one instruction well. Context engineering is broader: an agent runs many steps, and at every step something decides what goes into the window. The goal is the smallest set of high-signal tokens that makes the right answer likely (Anthropic).
  - The main options, one line each. AGENTS.md: a plain file with the instructions every session needs, always loaded (Claude Code reads CLAUDE.md, the same idea). Skills: knowledge for one kind of task that loads only when the task needs it. Tools and MCP: what the agent can look up and do. Retrieval (RAG): fetch the right documents when needed, paste them into the prompt and let the model answer from them. Subagents: a helper agent that works in its own clean context and returns only a summary, so the main context stays small. Compaction: summarise the oldest part of the history.
  - Four groups after Lance Martin, notes only: write (notes, memory files), select (RAG, tool search, MCP, skills), compress (summaries, compaction), isolate (subagents, sandbox).
- **Visual**: No source line. Everything appears step by step. Left, "Why: three limits of the LLM", three small cards: Limited attention (the LLM degradation chart `img/attention-llm.png`, small), Frozen (knowledge stops at the cut-off), Generic (no company data). Right, "How: curate the context window", a dashed "Context window" box with six chips, each with an icon and one line: AGENTS.md (always loaded), Skills (loaded when needed), Tools and MCP (look up and act), Retrieval (the right documents), Subagents (own clean context), Compaction (summarise history). At the bottom a navy statement: "The goal: the smallest set of high-signal tokens that makes the right answer likely."
- **Linked content**:
  - `[added]` [Effective context engineering for AI agents](https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents), Anthropic Engineering
  - `[added]` [Context engineering for agents](https://rlancemartin.github.io/2025/06/23/context_engineering), Lance Martin: write, select, compress, isolate
  - `[added]` [AGENTS.md](https://agents.md), the generic instructions file for coding agents
  - `[verify]` Du et al., [Context Length Alone Hurts LLM Performance Despite Perfect Retrieval](https://arxiv.org/abs/2510.05381) (arXiv:2510.05381): source of the chart
  - [PXL deck "Agentic AI in Production", slides 39 and 40](https://docs.google.com/presentation/d/16OnOb5z-AYa88YFkt09z9he3psj45-l61xJ3wVDB-AA/edit?slide=id.g3db9eacba3a_0_628#slide=id.g3db9eacba3a_0_628)
- **TODO**: This slide replaces four: limited attention, limitations of the agent, context engineering and skills. Skills lost their own slide on purpose; the folder structure and progressive disclosure are in git history.

---

## 33. The Turing test today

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

## 34. AI completes ever longer tasks

- **Section**: History
- **Timeline**: agents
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

## 35. The harness landscape

- **Section**: From LLM to agent
- **Timeline**: agents
- **Title**: Harnesses differ in how much of the stack they provide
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
  - Low-code tools, Microsoft Copilot Studio, n8n and Databricks Genie, have the loop and the tools out of the box. Copilot Studio and n8n add a visual canvas and a workflow engine with an agent step inside. Databricks Genie is a ready-made agent for questions on your data: you configure its instructions, example queries and the tables it may use. It also comes with its own LLM, hosted by Databricks, so there is no model to choose or connect (the tag "incl. LLM"). The model stays outside the harness: Genie only bundles the two. Skills and plugins are not their vocabulary.
  - The more is out of the box, the faster you start and the less you can change. The more is custom, the more control you have and the more you maintain. Pick the level that fits the own stack and the people who will maintain it. The landscape changes every few months.
- **Visual**: No source line. A dashed label "To be checked" in the header row. A coverage matrix with eight columns in four groups, each group with a line and a label above it: Core (Agent loop, Custom agentic workflows), Context management (Instruction files, Skills), Interfaces (Generic tools, Plugins, MCP servers) and User (User interface, the rightmost column). No LLM column and no axis. Rows, grouped under three pills that appear on their own click, frameworks on top (Framework and SDK, Ready-made, Low-code), with the logo (`img/logos/`, a Phosphor icon for OpenCode and Agno): Anthropic API SDK, Pydantic AI, Agno, Claude Agent SDK | GitHub Copilot, Claude Code and Claude apps, OpenClaw, OpenCode | Microsoft Copilot Studio, n8n, Databricks Genie. Each cell has one of three levels: dark purple (out of the box), light purple (configurable: settings, files, forms) or the lightest tint without an edge (custom: you build it in code). The Databricks Genie row carries a small "incl. LLM" tag next to its name: the only product here that bundles its own model. A legend at the bottom, visible from the start.
- **Linked content**:
  - `[added]` [AI-Assisted Coding Workshop](https://hub.knowledge.dataminded.com/publications/courses/ai-assisted-coding-workshop/)
  - `[added]` [Databricks AI/BI Genie](https://docs.databricks.com/aws/en/genie/): natural-language questions on your data
  - `[added]` [Pydantic AI](https://ai.pydantic.dev/), [Agno](https://www.agno.com/), [OpenClaw](https://openclaw.ai/), [OpenCode](https://opencode.ai/): project sites
  - Logos: [Lobe Icons](https://github.com/lobehub/lobe-icons) (MIT). The logos are trademarks of their companies.
- **TODO**: `[verify]` which level each product offers per layer (the cells are a first draft) and the descriptions and licences of each harness; this changes every few months.

---

## 36. AI in systems

- **Section**: History
- **Timeline**: agents
- **Title**: AI gets embraced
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

## 37. Logging

- **Section**: From LLM to agent
- **Timeline**: agents
- **Title**: An agent improves through tests and user feedback
- **Narrative**:
  - `[added]` An agent is never finished. Prompts, skills, tools and sources keep changing, so we keep measuring. You cannot improve what you cannot measure, and you cannot fix what you do not know is broken. The traces we log for every run (in a tool such as Phoenix) are the raw material for all five steps.
  - `[added]` Step 1, test the sub steps. A good end result is the product of many steps, so test them one by one. Start with retrieval, without the agent: give the search tool a question and check whether the right chunk (one passage cut from a document) comes back. If the expected chunk is at rank 2, the reciprocal rank is 0.5. Errors compound: 95% per step over 10 steps gives about 60% end-to-end success.
  - `[added]` Step 2, set up ground truth. Few real questions come with an answer. So we generate questions from the source chunks, in the style of the real questions, and the chunk a question came from is the expected answer. Later the verdicts of users add ground truth that we cannot write ourselves.
  - `[added]` Step 3, do regression testing. Pin the agent (a git commit: prompt, model, tools, skills) and the sources (a snapshot). Then re-run every logged question on both versions, several times, because the agent is non-deterministic. Something users were happy with that now fails is a regression, and nothing ships with one.
  - `[added]` Step 4, feedback sessions with users. A benchmark question has one expected chunk, but a researcher's question can span many papers. Only the researcher who asked can tell whether the answer is right. Plan the structure, the audience, the iteration and the timing before the first session, and expect that users do not always agree.
  - `[added]` Step 5, collect feedback and use it to improve. Every unhappy answer goes through the same loop: find the reason in the trace, build the fix, re-run the regression tests on the same snapshot. If something breaks, go back to the fix. Each verdict also joins the ground truth, so the next round of tests is better.
- **Visual**: Five numbered steps in two groups, each on its own click. Group "We test ourselves" with three cards in a row: 1 "Test the sub steps" (retrieval alone: five rank boxes with rank 2 highlighted and the score 0.5), 2 "Set up ground truth" (a source chunk leads to a generated question, with the chunk as the expected answer), 3 "Do regression testing" (a small grid of questions against two agent versions with check and cross marks, one regression marked). Group "We test with users" with two cards: 4 "Hold feedback sessions" (a researcher judges the answer), 5 "Collect feedback and improve" (unhappy answer, trace, fix, re-run tests). Under the cards, on the fifth click, a line with loop arrows: "Repeat: every verdict makes the next round of tests better".
- **Linked content**:
  - `[added]` Dataminded deck "AI Roadshow 2026 (KBC)", slides 49 to 74: why agents are hard to evaluate, the retrieval benchmark, user sessions, Phoenix traces, regression tests (Google Slides, internal)
  - [Anthropic: Demystifying evals for AI agents](https://www.anthropic.com/engineering/demystifying-evals-for-ai-agents)
- **TODO**: `[verify]` All of this slide is new and comes from the roadshow deck. Check the story and the numbers (rank 2 gives 0.5, 95% per step over 10 steps gives 60%), and check whether the examples may be reused outside that engagement. The working name Logging no longer fits: the slide is about evaluation, tracing is only one input.

---

## 38. Models beyond text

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

## 39. Choosing a model

- **Section**: Timeline
- **Timeline**: agents
- **Title**: Pick a model on capability, cost, efficiency and control
- **Narrative**:
  - After ChatGPT every lab ships models, and companies have to choose. A table of model names would be out of date in months. What stays valid are the trade-offs.
  - Two families. Commercial (closed) models are only available as a service through an API. Open-weight models publish the trained parameters: anyone can download them and run them on their own infrastructure. Open weights is not open source: most do not publish training data or code, and some licences add limits (Llama). MIT and Apache 2.0 allow almost everything.
  - Capability: commercial frontier models lead on hard reasoning and long agent runs. Open-weight models trail the frontier by a few months, close enough for many tasks.
  - Cost: commercial models charge per million tokens, and output costs about five times more than input. Every lab sells tiers, from fast and cheap to frontier. Between the fast and the frontier tier of one lab the price differs by up to a factor of 40, so the smallest tier that does the job is the biggest cost lever. Open weights have no token price, but cost GPUs, power and people.
  - Efficiency: size decides where a model runs. Compressed to 4 bits, a model needs about 0.55 GB per billion parameters. Many large open models are a mixture of experts: only a part of the parameters works on each token, which makes them fast, but all of them must fit in memory. Small language models (Gemma, Phi, small Qwen) run on a laptop.
  - Security and data: with a commercial API, data goes to the provider, under its contract and region. Open weights keep all data inside the own infrastructure, for example in an EU data centre.
  - Customisation: open weights can be fine-tuned freely. Commercial providers offer limited fine-tuning.
  - A common pattern: an agent uses a large model to plan and small models for the many simple steps. A test on the own use case is the only reliable comparison.
- **Visual**: No source line. A comparison table (dm-compare) with the rows capability, cost, efficiency, security and data, customisation and the columns "Commercial (closed)" and "Open weights", each cell one short line:
  - Capability | Frontier leader | A few months behind, close enough for many tasks
  - Cost | Per million tokens; up to 40x between fast and frontier tier | No token price; GPUs, power and people
  - Efficiency | Size is the provider's problem | Size decides the hardware: from a laptop (small) to a GPU cluster (large)
  - Security and data | Data goes to the provider | Data stays inside the own infrastructure
  - Customisation | Limited fine-tuning | Full control, fine-tune freely
  Under the table, on one click, a row of provider logos per column: OpenAI, Anthropic, Google | DeepSeek, Mistral, Qwen, Llama, gpt-oss, Gemma (`img/logos/`). Logos from Lobe Icons.
- **Linked content**:
  - `[added]` [Data Leadership Roundtable (June 2026)](https://hub.knowledge.dataminded.com/sessions/external-session/2026/data-leadership-roundtable/): self-hosting open-weight LLMs on EU infrastructure
  - `[added]` [Claude API pricing (October 2026)](https://benchlm.ai/anthropic/api-pricing), BenchLM: secondary source for the price difference between tiers
  - Logos: [Lobe Icons](https://github.com/lobehub/lobe-icons) (MIT). The logos are trademarks of their companies.
- **TODO**: `[verify]` the factor 40 between fast and frontier tier (Claude Haiku 5.5 against Claude Opus 5.5) against the official pricing page. This slide replaces the commercial and open-weight model tables, the data is in git history if a table is needed again.

---

## 40. Accessing the models and what it costs

- **Section**: Timeline
- **Timeline**: agents
- **Title**: How you reach a model decides how you pay for it
- **Narrative**:
  - An application can reach a model in several ways, and every route comes with its own cost model. The routes line up on a build versus buy spectrum, from software as a service to infrastructure you run yourself.
  - Buy: subscription per user. The chat apps and coding tools (Claude Pro and ChatGPT Plus about $20 a month, GitHub Copilot, Cursor). Fixed price per seat with usage limits. Simple, but flat-rate subscriptions are the most subsidised.
  - Pay per token: the API, directly from the vendor or through a cloud platform (AWS Bedrock, Azure AI Foundry, Google Vertex AI) or a data platform (Databricks, Snowflake). Input tokens (everything sent, including the full history on every call) and output tokens (about five times more, reasoning tokens included) are billed per million. Cached input costs about a tenth. Cloud platforms add the existing contract, access control and EU regions.
  - Router in between: a gateway such as OpenRouter (hosted) or LiteLLM (a proxy a company runs itself) puts hundreds of models behind one API key, to compare models, fall back when a provider is down and centralise budgets. Because most routes accept the same OpenAI-style request, switching often means changing the URL, the key and the model name.
  - Open-weight hosting: providers such as Groq, Together AI and Scaleway (EU) host open models and charge per token, without own GPUs.
  - Build: self-hosted with vLLM on own GPU servers or Ollama on a laptop. No per-token price, but the cost of GPUs, power and people, full control, and full responsibility for scaling and updates. Reserved capacity sits in between: cloud platforms rent dedicated model capacity for a fixed fee, worth it at high, constant load.
  - The real cost is higher than the price. The labs are funded by investors and run at a loss: OpenAI is projected to burn about $14 billion in 2026 (Axios), and according to SemiAnalysis Claude subscriptions use 42% of Anthropic's inference compute but bring in 10% of its revenue. At the same time the price for the same capability falls 5 to 10 times a year. Build a business case that still works if prices go up.
- **Visual**: A dashed label "To be checked" in the header row. A diagram from left to right, each part on its own click. Left: the application. In the middle an optional router box (OpenRouter, LiteLLM) with lines to five provider boxes on the right, each with logos (`img/logos/`): Vendor API (Anthropic, OpenAI, Google), Cloud platform (AWS Bedrock, Azure AI Foundry, Google Vertex AI), Data platform (Databricks, Snowflake), Open-weight hosting (Groq, Together AI, Scaleway), Self-hosted (vLLM, Ollama). Under the provider boxes a horizontal arrow from "Buy" to "Build" with the cost model under the matching routes: subscription per user (chat apps and coding tools), pay per token (APIs, platforms, hosting), own hardware (self-hosted). At the bottom a navy callout with a warning icon: "The real cost is higher: the labs run at a loss. Build a business case that survives price rises."
- **Linked content**:
  - `[added]` [AI companies like OpenAI, Google cover costs. But not forever.](https://www.axios.com/2026/03/12/ai-models-costs-ipo-pricing), Axios (March 2026)
  - `[added]` [Anthropic Claude subscription plan provides more value than OpenAI's, study says](https://www.theregister.com/ai-and-ml/2026/10/06/anthropic-claude-subscription-plan-provides-more-value-than-openais-study-says/5301470), The Register (October 2026), citing SemiAnalysis
  - `[added]` [OpenRouter](https://openrouter.ai/) and [LiteLLM](https://github.com/BerriAI/litellm): routers
  - `[verify]` [AWS Bedrock](https://aws.amazon.com/bedrock/), [Azure AI Foundry](https://azure.microsoft.com/en-us/products/ai-foundry), [Google Vertex AI](https://cloud.google.com/vertex-ai): which labs each platform offers
  - Logos: [Lobe Icons](https://github.com/lobehub/lobe-icons) (MIT) and [Simple Icons](https://simpleicons.org/) (CC0). The logos are trademarks of their companies.
- **TODO**: `[verify]` all prices and plan details against the official pricing pages. This slide combines the old slides "Model inference" and "LLM costs"; the pricing table (seat plus credits, per outcome, reserved capacity) is in git history.

---

## 41. Intermezzo: vocabulary

- **Section**: Intermezzo
- **Timeline**: agents
- **Title**: Intermezzo: vocabulary
- **Narrative**:
  - Intermezzo at the end of the timeline: a recap of the terms from the last slides, in two groups, the model and the agent, before moving on to what agents are used for.
  - The model. Token: the unit the model reads and writes, about three quarters of an English word; context windows, usage and prices are counted in tokens. Context window: the maximum number of tokens a model can handle in one call, instructions, input and answer together. Frontier model: one of the most capable models of the moment, closed and only available through an API. Open weights model: the trained parameters are published, so it can be downloaded and run on own infrastructure. SLM: a small language model that runs on a laptop, phone or edge device.
  - The agent.
  - An agent is an LLM that keeps calling tools in a loop, deciding the next step itself, until it decides the job is done.
  - The harness is the code around the model: orchestration, tools and memory. Harness plus LLM is the agent.
  - A tool is a function the LLM can ask the harness to run: its eyes to read the world and its hands to change it.
  - MCP, the Model Context Protocol, is an open standard for offering tools: a vendor maintains one server that every agent can use.
  - Context engineering is curating what goes into the context window at every step: not too much, not too little.
  - AGENTS.md is a plain file with instructions that is always loaded into the context. Claude Code calls it CLAUDE.md.
  - A skill is a folder with a SKILL.md and linked files that the agent loads in layers, only when a task needs it (progressive disclosure).
  - A subagent is an agent started by another agent to do part of a task in its own clean context.
  - A trace is the record of every LLM call and tool call in a turn, used to debug, measure and audit an agent.
- **Visual**: The vocabulary icon `img/vocabulary.png` at the top right, level with the title, as on every vocabulary slide. Below, two compact tables (dm-compare) next to each other, each with Term and Definition: "The model" (5 rows) on the left and "The agent" (9 rows) on the right:
  - Token | A piece of text the model reads and writes, about three quarters of an English word. Usage and prices are counted in tokens.
  - Context window | The maximum number of tokens a model can handle in one call: instructions, input and answer together.
  - Frontier model | One of the most capable models of the moment, such as GPT, Claude or Gemini. Closed, only available through an API.
  - Open weights model | A model whose trained parameters are published, so it can be downloaded and run on own infrastructure.
  - SLM | Small language model: small enough to run on a laptop, phone or edge device.
  - Agent | An LLM that keeps calling tools in a loop, deciding the next step itself, until it decides the job is done.
  - Harness | The code around the model: orchestration, tools and memory. Harness plus LLM is the agent.
  - Tool | A function the LLM can ask the harness to run: its eyes (read the world) and hands (change it).
  - MCP | Model Context Protocol: an open standard for offering tools, so a vendor maintains one server for every agent.
  - Context engineering | Curating what goes into the context window at every step: not too much, not too little.
  - AGENTS.md | A plain file with instructions that is always loaded into the context. Claude Code calls it CLAUDE.md.
  - Skill | A folder with a SKILL.md and linked files that the agent loads in layers, only when a task needs it.
  - Subagent | An agent started by another agent to do part of a task in its own clean context.
  - Trace | The record of every LLM call and tool call in a turn, to debug, measure and audit an agent.
- **Linked content**:
  - Icon: [Flaticon, icon 8086346](https://www.flaticon.com/free-icon/8086346)

---

## 42. Agentic capabilities

- **Section**: Agentic capabilities
- **Type**: Section divider
- **Visual**: Subtitle "Where agents deliver value today".

---

## 43. Three areas

- **Section**: Agentic capabilities
- **Title**: 3 agentic use cases
- **Narrative**:
  - Three areas where we see agents work in practice. Each gets a few slides; talk to your data has its own module in the AI Academy.
  - Terms in the cards. Coding agent (software delivery card): an agent that reads, writes, runs and reviews code. SDLC (software delivery card): the software development life cycle: plan, build, test, review, release and operate. Dark factory (business process automation card): a process that runs with almost no humans in the loop, like a factory that runs with the lights off because no people work in it. Most organisations are far from that.
- **Visual**: Three numbered cards with icons:
  1. Agentic software delivery: agents write, test and review code. With two short term definitions under it: coding agent and SDLC.
  2. Talk to your data: business users ask questions to data in plain language.
  3. Business process automation: agents take over steps between systems that need judgement. With a short term definition under it: dark factory.

---

## 44. Why agentic software delivery is a hot topic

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
- **Visual**: No source line. Top: four cards in a row, each on its own click: Fast adopters (developers are tech people and try new tools early), Structured languages (strict syntax and clear conventions), Verifiable outcome (tests, compilers and linters say pass or fail) and Plenty of examples (open-source code, documentation and Stack Overflow in the training data). Bottom, only after the fourth card: the caption "The developer desktop, step by step" (it appears together with the first picture, not before) and five hand-drawn pictures in the style of the slide 24 pictures, with an arrow between them, each on its own click: (1) `img/desk-1-paste.png` Caption "IDE copy paste": a chat window and an editor with a "copy and paste" arrow; (2) `img/desk-2-sidebar.png` Caption "IDE": an editor with a narrow agent panel on the right; (3) `img/desk-3-half.png` Caption "IDE": the agent panel takes half of the window; (4) `img/desk-4-terminal.png` Caption "terminal": a full terminal agent view; (5) `img/desk-5-parallel.png` Caption "terminals": four agent panes in a terminal multiplexer. Below the pictures, each on the same click as its picture: the logos of the tools shown (ChatGPT and VS Code under picture 1, VS Code under pictures 2 and 3, Claude under pictures 4 and 5, plus cmux under picture 5; `img/logos/openai.svg`, `vscode.svg`, `claude.svg`, `cmux.png`), and under the logos a timeline with a dot per picture: Start of ChatGPT, Start of 2024, End of 2024, Mid 2025, Start of 2026. After the last dot the line turns into a dashed line to show the future. `[verify]` the dates.
- **Linked content**:
  - `[added]` [AI-Assisted Coding Workshop](https://hub.knowledge.dataminded.com/publications/courses/ai-assisted-coding-workshop/)
  - `[added]` [Lightning & Breakfast: Development with AI special](https://hub.knowledge.dataminded.com/sessions/facts-and-breakfast/2026/lightning-and-breakfast-development-with-ai-special/)
- **TODO**: `[verify]` the order and the wording of the five desktop steps.

---

## 45. Vibe coding vs full SDLC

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
- **Visual**: Two cards next to each other, each on its own click. Left, "Vibe coding": the meme "how to be a vibe coder" (`img/vibe-coder-meme.png`, six panels: open the code editor, prompt the AI, view the output, get a bunch of errors, ask the AI to fix them, now it is somehow worse), credited in the source line to [programmerhumor.io](https://programmerhumor.io/ai-memes/how-to-be-a-vibe-coder-g2lw). Right, "Full SDLC with a harness": the picture from the article (`img/sdlc-feedforward-feedback.png`, supplied by the team as `images/sdlc.png`): feedforward guides on the left (LSP, architecture.md, /how-to-test, AGENTS.md, MCP knowledge graph, /xyz-api-docs) feeding the coding agent over time, feedback sensors on the right in four stages (initial generation, self-correction loop, human review, pipeline), a loop arrow from the pipeline back to the agent, inferential controls in pink and computational ones in teal. No schematic of our own. Source line: Böckeler, martinfowler.com, and the meme credit.
- **Linked content**:
  - `[added]` [Harness engineering for coding agent users](https://martinfowler.com/articles/harness-engineering.html), Birgitta Böckeler, martinfowler.com: guides and sensors, computational and inferential controls, the steering loop and the change lifecycle
  - `[added]` [TechEx: AI code reviews with CodeRabbit and Sourcery](https://hub.knowledge.dataminded.com/publications/techex/season-2/ai-code-reviews-with-coderabbit-and-sourcery/) (Hannes De Smet)
  - `[added]` [Data Playbook S1E2: What not to build with AI](https://hub.knowledge.dataminded.com/publications/the-data-playbook/season-1/ep2-what-not-to-build-with-ai-avoiding-the-new-technical-debt-in-data-driven-organizations/)

---

## 46. What makes talk to your data hard

- **Section**: Talk to your data
- **Title**: Talk to your data
- **Narrative**:
  - Left, the dream: Sofie, a sales manager, asks a data assistant about net revenue per region and a follow-up about France (taken over from the Talk to your data module, the numbers are illustrative). Right, three things that go wrong behind such an answer.
  - Coding has tests as guardrails. Analytics often has a single correct answer from a single correct source, and no automatic way to prove an answer is right.
  - Three typical failures: entity ambiguity (which "revenue"?), stale data, and retrieval failure (the agent picks the wrong table).
  - One wrong number and business users stop trusting the tool.
  - The "Talk to your data" module of the AI Academy goes deep into this.
- **Visual**: No source line. The conversation appears first; then the caption "Three difficulties" with the three cards, one after the other. Two columns. Left, on one click: the conversation of Sofie (sales manager, `avatars/person-6.png`) with the data assistant, as on the Data Consumer slide of the Talk to your data module (`TTYD/slides.md`): net revenue per region last quarter compared to target, then why France is below target (illustrative numbers). Right, under the caption "Three difficulties", three cards stacked vertically, each on its own click, with the icon and the title next to each other and a warning icon at the right end: Entity ambiguity (which "revenue": gross, net, booked?), Data staleness (the table was last refreshed 2 months ago), Retrieval failure (5,000 tables, the agent picks the wrong one).
- **Linked content**:
  - AI Academy module "Talk to your data" (`TTYD/`)
  - `[verify]` [How Anthropic enables self-service data analytics with Claude](https://claude.com/blog/how-anthropic-enables-self-service-data-analytics-with-claude)

---

## 47. Text-to-SQL and RAG

- **Section**: Talk to your data
- **Title**: Tables need text-to-SQL, documents need RAG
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

## 48. Automate business processes

- **Section**: Business processes
- **Title**: Dark factory
- **Narrative**:
  - A business process is a series of steps that people repeat for every case: a claim comes in, an invoice arrives, a customer sends an email. Business process automation means a computer does steps of that process instead of a person.
  - We know classic automation: IT automation, scripts, workflow tools and RPA, robotic process automation. It handles steps with fixed rules and known inputs. It is deterministic, fast and repeatable, but it breaks when the input is messy, such as a free-text email or a scanned form.
  - An agent adds the steps that need reading and judgement. It perceives the context, reasons over messy information, decides and calls tools to act. The diagram shows an insurance claim. The customer submits a claim, IT automation validates the data, three agent steps assess fraud and risk, decide the settlement and draft the closing letter, and IT automation executes the payout. The claim is paid in minutes. This is straight-through processing: no person touches the case, and it takes seconds to minutes instead of days.
  - The human stays in the loop. In the example about 5% of the cases are complex, disputed or high-value. The agent escalates those, and an expert handles them and stays accountable. The 5% is an illustration from our own material, the real share depends on the process and on how much we trust the agent.
  - Agents, IT automation and humans go hand in hand. We use each where it is strongest: fixed rules for the predictable steps, agents for the judgement steps, people for accountability and hard cases.
  - The goal is to apply AI to reduce manual work and the throughput time of jobs.
- **Visual**: No source line. A dashed label "To be checked" in the header row. A process drawn as seven boxes in a row, with a small label above each: New claim submitted (customer), Validate data (IT automation), Assess fraud and risk, Decide settlement and Draft closing letter (AI agent, purple), Execute payout (IT automation) and Paid in minutes (outcome, navy). On the first click a dashed box "Human in the loop: complex, disputed or high-value claims, about 5% of cases" appears below the three agent steps, with dashed arrows "escalates when unsure". On the second click three cards explain the roles: Standard IT automation (fixed rules and known inputs, deterministic, fast, repeatable), AI agent (reads messy information, reasons, decides, calls tools) and Human in the loop (stays accountable, handles the escalated edge cases).
- **Linked content**:
  - [Dataminded Facts & Breakfast: In Touch, 26 June 2026](https://hub.knowledge.dataminded.com/sessions/facts-and-breakfast/2026/2026-06-26-f-and-b-in-touch/) (internal): the claims example, "AI agents go hand-in-hand with humans and IT automation"
- **TODO**: `[verify]` the 5% and the step names, they are illustrative.

---

## 49. Intermezzo: vocabulary

- **Section**: Intermezzo
- **Title**: Intermezzo: vocabulary
- **Narrative**:
  - A recap of the terms from the section on agentic capabilities.
  - A coding agent is an agent that reads, writes, runs and reviews code, such as Claude Code or GitHub Copilot.
  - SDLC is the software development life cycle: plan, build, test, review, release and operate.
  - Vibe coding, a term by Andrej Karpathy from February 2025, is describing what you want and accepting whatever the agent writes, without reading the code. Fine for prototypes.
  - Agentic engineering keeps the speed of coding agents and adds guardrails: a spec, tests the agent must pass, human review and instructions that encode the team's standards.
  - A dark factory is a process that runs with almost no humans in the loop, like a factory with the lights off.
  - The semantic layer holds the business definitions, such as metrics and entities, outside the BI tool, so an agent can use them and a question about revenue always means the same revenue.
  - Talk to your data: business users ask questions about data in plain language and an agent answers from a semantic model.
  - RPA, robotic process automation, is classic automation: scripts that click through steps with fixed rules. Agents take over the steps that need judgement.
  - Human in the loop: a person checks or approves the decisions that have impact.
- **Visual**: The vocabulary icon `img/vocabulary.png` at the top right, level with the title, as on every vocabulary slide. Below, a simple two-column table (dm-compare) with Term and Definition:
  - Coding agent | An agent that reads, writes, runs and reviews code, such as Claude Code or GitHub Copilot.
  - SDLC | The software development life cycle: plan, build, test, review, release and operate.
  - Vibe coding | Describing what you want and accepting whatever the agent writes, without reading the code. Fine for prototypes.
  - Agentic engineering | Keeping the speed of coding agents and adding guardrails: a spec, tests, review and shared standards.
  - Dark factory | A process that runs with almost no humans in the loop, like a factory with the lights off.
  - Semantic layer | Business definitions, such as metrics and entities, stored outside the BI tool so an agent can use them.
  - Talk to your data | Business users ask questions about data in plain language and an agent answers.
  - RPA | Robotic process automation: scripts that click through steps with fixed rules.
  - Human in the loop | A person checks or approves the decisions that have impact.
- **Linked content**:
  - Icon: [Flaticon, icon 8086346](https://www.flaticon.com/free-icon/8086346)

---

## 50. Thank you

- **Type**: End
- **Title**: Thank you

