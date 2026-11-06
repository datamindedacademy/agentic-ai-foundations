# Agentic AI foundations: slide outline

> This outline and the deck generated from it were created with the help of AI (Claude).

This outline is the source of truth for the deck. The process is always:

1. Change the content here.
2. Convert the outline into `slides.md` (one `##` here = one slide there, same order, same number).
3. Render and review the slides.

Never edit `slides.md` without changing the outline first.

Fields per slide:

- **Section**: the chapter the slide belongs to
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

## 3. Example 1: Atlas

- **Section**: Dataminded examples
- **Title**: Most of Atlas is engineering and user feedback
- **Narrative**:
  - Atlas is an AI assistant we built for imec, to replace their earlier tool Guru. It has to do two things that pull in opposite directions. Users want to find relevant information easily. imec wants information to stay as closed as necessary and as open as possible.
  - The solution looks simple on paper. A researcher asks a question in Microsoft Teams. The request passes a gateway with a firewall and reaches the agent. The agent calls retrieval tools, which first check whether the user may see a document and then search indexes that are filled from PTW slides, publications and HR data.
  - The agent is the purple box, one box in the picture. Everything around it is engineering: making the system scalable, secure, connected to the data platform, observable and reachable from Microsoft clients. The team's own summary: GenAI is 80% engineering.
  - The second half of the work is users. Two test sessions shaped the product. In January the first session ended with "This is worse than it was in the PoC". We added HR data and improved retrieval and the agent. In March a user said "I'm pleasantly surprised". A plan for testing and a structured way to collect feedback matter as much as the model.
- **Visual**: Three blocks, each on its own click. 1. Two requirement pills side by side: "Users: easily find relevant information" and "imec: keep information as closed as necessary, as open as possible". 2. A diagram of the solution, left to right: researcher, Teams chat, gateway with firewall, the agent (purple, the only filled box), retrieval tools, search indexes, ingested data (PTW slides, publications, HR data), with a document access check under the retrieval tools. Legend: purple is the agent, outlined is engineering. 3. Two cards: a big "80%" with "of the work is engineering: scalable, secure, connected to data, observable", and a feedback loop with three steps: January session ("This is worse than it was in the PoC"), improve (add HR data, better retrieval and agent), March session ("I'm pleasantly surprised").
- **Linked content**:
  - imec Atlas case study, Dataminded Google Slides deck (internal): requirements slide, architecture slide, feedback slides
- **TODO**: `[verify]` that we may show the client name imec and the architecture in a training. The diagram is simplified from the full architecture slide.

---

## 4. Slack shares to Knowledge Hub

- **Section**: Dataminded examples
- **Title**: An agent turns Slack shares into curated knowledge
- **Narrative**:
  - At Dataminded colleagues share talks, articles and tools in Slack all day. The post by Kris Peeters on a talk by Kent Beck is a typical case: a link, a short comment, a thread with seven replies, and Jelle De Vleminck adding his notes from the talk. In a busy channel such a post scrolls out of sight within days.
  - The agent turns this stream into a curated library. It reads the channel for shared links, opens each link and reads the content, writes a short summary, gives the post a type, such as Tool or Learning, adds tags for themes and technologies, and publishes a card on the External Content page of our Knowledge Hub. Each card shows the source and the date, the title, the summary, how many replies and reactions the post got and who shared it, so the discussion stays attached. The page has search and filters.
  - This is a good job for an agent. The work is reading and judging: what is this, who is it for, which two sentences matter. It repeats for every post, and a mistake is cheap to fix, because a card can be edited or removed. The same profile appeared on the business process slides.
  - The building blocks are the ones in this module: tools to read Slack and fetch pages, instructions on what a good summary and a good set of tags look like, and a person who can correct a card.
- **Visual**: Two screenshots with an agent in between, each on its own click. Left, the Slack screenshot (`img/slack-shares.png`, from `images/slack.png`): Kris Peeters shares a talk by Kent Beck, Jelle De Vleminck replies in the thread with notes, caption "1. Slack: colleagues share talks and articles and discuss them in threads". In the middle, inside a card, a robot icon, "Agent" and four steps: reads shared links, summarises the content, adds a type and tags, publishes a card, with an arrow to the right. Right, the Knowledge Hub External Content page (`img/knowledge-hub-external.png`, from `images/knowledge hub.png`), caption "2. Knowledge Hub: one card per share: summary, tags and the discussion count".
- **Linked content**:
  - Dataminded Knowledge Hub, External Content page (internal)
- **TODO**: `[verify]` how the agent runs (schedule, tools, who reviews) and which types and tags it assigns. The screenshots show internal content and colleagues by name.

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

## 6. Agenda

- **Type**: Agenda
- **Title**: Today we go from chess computers to agents at work
- **Visual**: Three numbered cards stacked vertically, one per row:
  1. A short history of AI: from hand-written rules to machine learning to large language models.
  2. AI systems dissected: the LLM as a token generator, and what turns it into an agent.
  3. Agentic capabilities: software delivery, talk to your data and business processes.

---

## 7. A short history of AI

- **Section**: History
- **Type**: Section divider
- **Visual**: Subtitle "From chess computers to ChatGPT".

---

## 8. Early AI: hand-written rules

- **Section**: History
- **Title**: Rule-based AI saw two hype cycles and two winters
- **Narrative**:
  - 1950: Alan Turing asks "Can machines think?" and proposes the imitation game, later called the Turing test.
  - 1956: the Dartmouth workshop coins the term "artificial intelligence". For decades AI means symbolic AI: humans encode knowledge as rules and search.
  - 1966: Joseph Weizenbaum builds ELIZA at MIT, the first chatbot. It mimics a therapist by matching patterns and turning sentences into questions. People attributed real understanding to it, even though it understood nothing: the "ELIZA effect". Compare with ChatGPT later today.
  - 1974-1980: the first AI winter. Promises were not met, the Lighthill report (UK, 1973) was damning and DARPA cut funding.
  - 1980s: expert systems capture specialist knowledge in thousands of if-then rules. XCON saved its company millions per year and kicked off industry adoption.
  - Late 1980s-1990s: the second AI winter. Expert systems proved expensive to maintain, hard to update and brittle on unusual input. The market for specialised LISP machines collapsed in 1987.
  - 1997: IBM's Deep Blue beats world chess champion Garry Kasparov. It didn't learn the game: it searched hundreds of millions of positions per second with rules tuned by chess experts. Impressive, but it could only play chess.
  - Takeaway: the world has too many cases to write a rule for each one. And AI has seen hype and winters before: booms and busts are part of its history.
- **Visual**: Top: a hype curve across the full width (rising and falling line) with seven milestones: 1950 Turing test, 1956 Dartmouth, 1966 ELIZA, 1974-80 first AI winter (in a dip), 1980s expert systems (on a peak), 1987-93 second AI winter (in a dip), 1997 Deep Blue. Below: two pictures side by side with a caption: an ELIZA conversation (`img/eliza.png`, public domain) and the Deep Blue machine (`img/deep-blue.jpg`, James the photographer, CC BY 2.0).
- **Linked content**:
  - `[added]` [History of artificial intelligence](https://en.wikipedia.org/wiki/History_of_artificial_intelligence), Wikipedia
  - `[added]` [AI winter](https://en.wikipedia.org/wiki/AI_winter), Wikipedia: dates and causes of both winters
  - `[added]` [12 game-changing moments in the history of AI](https://www.livescience.com/technology/artificial-intelligence/12-game-changing-moments-in-the-history-of-ai), Live Science
  - `[added]` [IBM: Deep Blue](https://www.ibm.com/history/deep-blue)
  - Images: [ELIZA conversation](https://commons.wikimedia.org/wiki/File:ELIZA_conversation.png) (public domain), [Deep Blue](https://commons.wikimedia.org/wiki/File:Deep_Blue.jpg) (James the photographer, CC BY 2.0)
- **TODO**: Proposals for this slide, pick one or combine (option A is on the slide now):
  - A. Hype cycles and winters (current). AI has had booms and busts before.
  - B. ELIZA vs ChatGPT. Open with a live ELIZA demo (e.g. https://web.njit.edu/~ronkowit/eliza.html), let the room chat with it, then ask why ChatGPT feels so different. Introduces the "ELIZA effect": people see understanding where there is none.
  - C. Deep Blue (1997) vs AlphaGo (2016). Chess was won with search and expert rules; Go has too many positions for that and was won by learning from games. A perfect bridge to the machine learning slide. Clip: [AlphaGo, the movie](https://www.youtube.com/watch?v=WXuK6gekU1Y) (DeepMind, free on YouTube).
  - D. Turing's question as an opener: show the first line of "Computing Machinery and Intelligence" (1950), "I propose to consider the question, 'Can machines think?'", and poll the room.

---

## 9. What is machine learning?

- **Section**: History
- **Title**: Deterministic logic vs machine learning
- **Narrative**:
  - Example: predict who survived the Titanic. The classic Kaggle dataset has 891 passengers with class, sex, age, fare and whether they survived. 38% survived.
  - Exact logic: a developer studies the problem and writes the rules. "Women and children first, and the higher classes got to the lifeboats first." Evaluate, analyse the errors, write more rules. The program becomes a long list of rules that is hard to maintain, and it only answers yes or no.
  - The data shows why rules are hard: 74% of women survived and 19% of men; 63% in first class, 47% in second, 24% in third. Many third-class women died, some first-class men survived. Every exception needs a new rule.
  - Machine learning flips this: give the algorithm the data and the answers (who survived), and it learns the rules itself. The result is a model that gives a probability: a 17-year-old woman in first class gets a high chance of survival, a 20-year-old man in third class a low one.
  - When the data changes, retrain the model instead of rewriting the rules.
  - The trade-off: a model is probabilistic. It is right most of the time, never all of the time, and it is harder to explain why it made a decision.
  - The schematics are redrawn after Géron, Hands-On Machine Learning, figures 1-1 and 1-2.
- **Visual**: Two columns, each a card, appearing one after the other (left first).
  - Left, "Exact logic: a human writes the rules": a code block with the rule `if (sex == "female" or age < 12) and pclass in (1, 2): survives = True`, the line "Every exception needs a new rule.", and below it the jonnified diagram of the traditional approach (`img/ml-traditional-approach.png`: Study the problem → Write rules → Evaluate → Launch, with Analyze errors looping back).
  - Right, "Machine learning: the algorithm learns from examples": a small table with three real rows from the dataset (class, sex, age, fare, survived): 3/male/22/7.25/no, 1/female/38/71.28/yes, 3/female/26/7.93/yes, and below it the jonnified diagram of the machine learning approach (`img/ml-machine-learning-approach.png`: Data feeds Train ML algorithm → Evaluate solution → Launch, with Analyze errors looping back).
  - No survival rates or model results on the slide; those stay in the narrative.
  - Top right, small, in the header row next to the section tag: the Kaggle Titanic competition banner (`img/kaggle-titanic.jpg`, from https://www.kaggle.com/competitions/3136/images/header).
  - The diagrams are Géron's figures 1-1 and 1-2, redrawn in Jonny's style with the jonnify skill (Gemini 2.5 Flash Image on Vertex AI). Both share the same styling: white background, black hand-drawn arrows, purple outlined boxes, an orange outlined decision diamond, no faces.
- **Linked content**:
  - `[added]` [Kaggle: Titanic, machine learning from disaster](https://www.kaggle.com/c/titanic)
  - `[added]` [How likely was one to survive on the Titanic?](https://hackernoon.com/how-likely-was-one-to-survive-on-the-titanic), HackerNoon: survival rates by sex and class
  - Aurélien Géron, Hands-On Machine Learning (O'Reilly), figures 1-1 "The traditional approach" and 1-2 "Machine learning approach" (source images in `../images/traditional approach.png` and `../images/machine learning.png`). Also figure 1-3: the model adapts automatically when the data changes.

---

## 10. Machine learning solves new problems

- **Section**: History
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

## 11. What enabled machine learning

- **Section**: History
- **Title**: The AI boom
- **Narrative**:
  - Most ideas behind neural networks are decades old. They only became practical when three things came together.
  - Compute: GPUs were built for video games, a huge consumer market that kept them cheap. They turned out to be ideal for the parallel maths in neural networks, and Nvidia's CUDA (2007) made them programmable for general computing. GPU compute per dollar doubled roughly every 2.5 years between 2006 and 2021 (Epoch AI). In 2012 AlexNet was trained in five to six days on two Nvidia GTX 580 gaming GPUs.
  - Data: digitisation produced data at a scale never seen before. IDC estimates about 2 zettabytes of data were created worldwide in 2010 and about 64 zettabytes in 2020. Crowdsourcing made labelling affordable: on Amazon Mechanical Turk (launched 2005), about 49,000 workers in 167 countries labelled the 14 million images of ImageNet between 2008 and 2010.
  - Algorithms and tooling: deep networks were hard to train because the signal faded on its way through many layers. Better starting weights (Glorot and Bengio, 2010) and the combination of careful initialisation and momentum (Sutskever, Martens, Dahl and Hinton, ICML 2013) made deep networks trainable, together with ReLU activations and dropout. AlexNet won the 2012 ImageNet competition with a top-5 error of 15.3%, against 26.2% for the runner-up. Google open-sourced TensorFlow in 2015 and Meta released PyTorch in 2016: everyone could build on top of the same tools and published models.
  - The graph (after Andrew Ng): traditional algorithms (logistic regression, SVMs) improve with more data and then level off. Neural networks keep improving, and the bigger the network, the more data it can use. That is why the three ingredients together mattered: big networks need big compute and big data. The graph is a conceptual sketch, not measured data.
- **Visual**: A dashed label "To be checked" in the header row. No source line. Two columns.
  - Left: three stacked cards:
    - Compute: Gaming made GPUs cheap. GPU compute per dollar doubled every ~2.5 years (2006-2021). AlexNet (2012) trained on two gaming GPUs.
    - Data: Digitisation: ~2 ZB of data created in 2010, ~64 ZB in 2020. On Mechanical Turk, 49,000 people labelled ImageNet's 14 million images.
    - Algorithms and tooling: Better initial weights (Glorot 2010, Sutskever 2013) made deep networks trainable. Open-source TensorFlow (2015) and PyTorch (2016) let everyone build on top.
  - Right: the performance graph moved from slide 8, redrawn after Andrew Ng: x-axis "Amount of data", y-axis "Performance", four curves (traditional ML levels off; small, medium and large neural networks rise higher), with a legend in the top-left corner.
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

## 12. Attention is all you need

- **Section**: History
- **Title**: The problem with text
- **Narrative**:
  - Text is a sequence: the meaning of a word depends on the words around it, sometimes far away. Example: "The keys that the man who visited us last week left on the kitchen table are gone." To pick "are" over "is", the model must remember "keys".
  - A recurrent neural network (RNN) reads text the way we read a sentence aloud: one word at a time. At each step it takes the next word and a memory of everything so far (the hidden state), updates that memory and passes it on. After the last word, the memory is turned into an output: a class (is this review positive?), a translation or the next word.
  - Two problems: slow, because each step waits for the previous one, so training can't run in parallel on GPUs. And forgetful, because the whole sentence has to fit into one memory that gets overwritten step by step, so early words fade.
  - 2014: Bahdanau and colleagues add attention to RNNs: when generating each word, the model looks back at all input words and weighs how relevant each one is. Better, but still word by word.
  - 2017: eight researchers at Google publish "Attention Is All You Need" (12 June 2017). The transformer drops the recurrence completely: self-attention lets every word look at every other word directly, so "are" connects straight to "keys". Positional encodings keep track of word order.
  - Because all words are processed at the same time, training runs in parallel on GPUs. The big model trained in about 3.5 days on 8 Nvidia P100 GPUs and beat the state of the art in English-German and English-French translation.
  - The "T" in GPT stands for transformer. Every major LLM today is built on it, and the paper has over 250,000 citations.
- **Visual**: A dashed label "To be checked" in the header row. Two cards side by side, appearing one after the other, each with a jonnified diagram on top and two lines of text:
  - "Recurrent network: one word at a time": `img/rnn.png` (the words "The keys are gone" each feed an RNN cell; the cells pass "memory" to the right; the last cell feeds "Output"). Text: "Each step reads one word and passes a memory to the next. Slow, and early words fade."
  - "Transformer (2017): all words at once": `img/attention.png` (the same four words feed one attention block where every word connects to every other word; the block feeds "Output"). Text: "Attention links every word to every other word directly. All words train in parallel on GPUs."
- **Linked content**:
  - `[added]` [Attention Is All You Need](https://en.wikipedia.org/wiki/Attention_Is_All_You_Need), Wikipedia
  - Vaswani et al., [Attention is all you need](https://arxiv.org/abs/1706.03762) (2017)
  - `[added]` Bahdanau, Cho, Bengio, [Neural Machine Translation by Jointly Learning to Align and Translate](https://arxiv.org/abs/1409.0473) (2014)
  - [Architecture of RNN-based text classification models](https://www.researchgate.net/figure/Architecture-of-the-RNN-based-text-classification-models_fig1_359067185), ResearchGate: the unrolled RNN diagram the RNN schema is based on
  - The full transformer architecture diagram: [Wikimedia Commons](https://commons.wikimedia.org/wiki/File:The-Transformer-model-architecture.png) (Yuening Jia, CC BY-SA 3.0), file kept as `img/transformer-architecture.png`. It was replaced on the slide by a simple attention schema because the jonnify model could not redraw the full architecture faithfully.
  - Both schemas were drawn for this deck and redrawn in Jonny's style with the jonnify skill (Gemini 2.5 Flash Image on Vertex AI).

---

## 13. The service that shook the world

- **Section**: History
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

## 14. AI in systems

- **Section**: History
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

## 15. AI completes ever longer tasks

- **Section**: History
- **Title**: AI task length doubles about every seven months
- **Narrative**:
  - METR measures how long a software task can be, in human working time, before a model fails at it half of the time: the 50% time horizon.
  - GPT-2 (2019) and GPT-3 (2020) managed tasks of seconds. GPT-4 (2023) a few minutes. By late 2025 the best models handle tasks that take a human several hours, such as fixing bugs in a small Python library or exploiting a buffer overflow.
  - Over six years the horizon doubled about every seven months, and the pace sped up in 2024-2025. The chart shows Claude Opus 4.5 at almost five hours, with a wide error bar.
  - This is the shift from chatting to acting: a model that can keep going for hours can work as an agent. The next chapter shows how that works.
- **Visual**: The METR chart `img/metr-long-tasks.jpg` (time horizon of software engineering tasks LLMs complete 50% of the time, by release date, GPT-2 to Claude Opus 4.5), centred and as large as possible.
- **Linked content**:
  - `[added]` [Measuring AI Ability to Complete Long Tasks](https://metr.org/blog/2025-03-19-measuring-ai-ability-to-complete-long-tasks/), METR (March 2025): the method and the seven-month doubling time
  - Chart via [Simon Willison's weblog](https://static.simonwillison.net/static/2025/metr-long-task-2025.jpg) (2025)
- **TODO**: `[verify]` the Claude Opus 4.5 figure and check whether METR has published a newer chart.

---

## 16. A rollercoaster ride

- **Section**: History
- **Title**: none
- **Narrative**:
  - Since November 2022 the field has not stood still for a single month: new models, new tools, record investments, bold promises and painful setbacks follow each other at high speed.
  - Ups: every few months a new model beats the previous one, and the tasks AI can take on keep getting longer (previous slide).
  - Downs: AI-first bets that backfired, pilots without measurable return, hallucinations in the news and talk of a bubble.
  - Everyone is on the ride, whether they chose it or not. The goal of this session: understand how the ride works, so the loops are less of a surprise.
- **Visual**: No title on the slide, the photo speaks for itself. The rollercoaster photo `img/rollercoaster.jpg` (a train upside down in a corkscrew loop), large and centred.
- **Linked content**:
  - Photo: [ACE (American Coaster Enthusiasts)](https://www.aceonline.org/resource/resmgr/ace360/2022/inversions-03.jpg)
- **TODO**: `[verify]` the photo licence before sharing the deck outside Dataminded.

---

## 17. Vocabulary

- **Section**: History
- **Title**: Vocabulary
- **Narrative**:
  - Three words that are used interchangeably in the news, but mean different things. Each one sits inside the previous one.
  - Artificial intelligence (AI): the broad field of making computers do tasks that normally need human intelligence. It includes the rule-based systems from the 1950s to the 1990s, such as ELIZA and Deep Blue.
  - Machine learning (ML): AI that learns the rules from examples instead of having them programmed, like the Titanic model. Deep learning, the neural networks behind the cat and dog example, is part of machine learning.
  - Large language model (LLM): a deep learning model with billions of parameters, trained on huge amounts of text to predict the next word. GPT, Claude and Gemini are LLMs. ChatGPT is an application built on top of one.
  - From here on, the session is about LLMs and the systems built around them.
- **Visual**: The vocabulary icon `img/vocabulary.png` (book with an A-Z speech bubble) at the top right, level with the title. Every vocabulary slide in the deck uses this icon, so the audience recognises them. Below, a simple two-column table (dm-compare) with Term and Definition:
  - AI | Computers doing tasks that normally need human intelligence.
  - Machine learning | AI that learns the rules from examples instead of having them programmed.
  - LLM | A machine learning model trained on huge amounts of text to predict the next word.
- **Linked content**:
  - Icon: [Flaticon, icon 8086346](https://www.flaticon.com/free-icon/8086346)
- **TODO**: `[verify]` the Flaticon licence: the free licence requires attribution to the author.

---

## 18. AI systems dissected

- **Section**: AI systems dissected
- **Type**: Section divider
- **Visual**: Subtitle "From token generator to agent".

---

## 19. Large language models

- **Section**: The LLM
- **Type**: Section divider
- **Visual**: Subtitle "Part 1: the model itself".

---

## 20. LLMs are neural networks

- **Section**: The LLM
- **Title**: LLM architecture
- **Narrative**:
  - A neural network only works with numbers, so the text goes through a few steps before the model can predict anything.
  - Tokens: the text is split into tokens, pieces of words. "The cat sat on a" becomes five tokens, each with a fixed ID from the model's vocabulary of about 200,000 tokens. Common words are one token, rare words are split into several pieces. In English a token is about three quarters of a word.
  - Embeddings: each token ID is looked up in a table and replaced by a vector, a list of thousands of numbers. Tokens with a similar meaning get similar vectors: "cat" sits close to "dog" and far from "spreadsheet". These vectors are learned during training.
  - Neural network: the transformer mixes the vectors with attention, so each token carries its context ("bank" next to "river" or next to "account"). The network itself is nothing more than billions of numbers, the parameters. Together they fit in one file.
  - Output: for every token in the vocabulary, the model gives a probability that it comes next. "mat" is the most likely, but "floor", "chair" and "bed" also get a share.
  - The model picks one token, usually one of the most likely ones (the temperature decides how adventurous it is), adds it to the text and starts again. A whole answer is generated token by token.
  - The token IDs are real (OpenAI's o200k tokenizer). The vector values and the probabilities are illustrative.
- **Visual**: No source line. The blocks appear one after the other: tokens, embeddings, the neural network, the next-token probabilities, and last the loop arrow with its note. One schematic drawing (inline SVG), left to right:
  - Tokens: five chips stacked vertically, `The` ` cat` ` sat` ` on` ` a`, each with its ID (976, 9059, 10139, 402, 261). Header "Tokens", subtitle "The cat sat on a".
  - Embeddings: an arrow from each token to a row of shaded squares (a vector), with "…". Header "Embeddings", subtitle "a vector per token".
  - Neural network: an input node per embedding, two hidden layers and an output layer, all connected. Header "Neural network", subtitle "billions of parameters".
  - Next token: an arrow from each output node to a horizontal probability bar: mat 41%, floor 18%, chair 12%, bed 9%, sofa 7%, other 13%. "mat" and its output node highlighted in purple.
  - A dashed purple loop from the probabilities back to the tokens: "add “mat” to the text and predict the next token".
- **Linked content**:
  - [PXL deck "Agentic AI in Production", slide 12](https://docs.google.com/presentation/d/16OnOb5z-AYa88YFkt09z9he3psj45-l61xJ3wVDB-AA/edit?slide=id.g3db9eacba3a_0_513#slide=id.g3db9eacba3a_0_513)
  - `[added]` [OpenAI Tokenizer](https://platform.openai.com/tokenizer): try tokenizing text live
  - `[added]` [Intro to Large Language Models](https://www.youtube.com/watch?v=zjkBMFhNj_g) (Andrej Karpathy)

---

## 21. Pre-training and limitations

- **Section**: The LLM
- **Title**: Training LLMs
- **Narrative**:
  - Pre-training compresses a chunk of the internet into the parameters. For Llama 2 70B: about 10TB of text, 6,000 GPUs for 12 days, about $2M and 1e24 FLOPS, resulting in a parameters file of about 140GB.
  - After pre-training, the model is fine-tuned with human feedback (RLHF) to become a helpful assistant.
  - The result is powerful but far from perfect:
    - Frozen: the model only knows what was in the training data, up to a cut-off date.
    - Generic: it doesn't have the company's own data.
    - Text only: it produces text, it doesn't DO anything.
  - The rest of the session shows how agents work around these limits: RAG and tools for fresh and own data, tools for actions.
- **Visual**: No source line. The upper part (the pre-training image with its numbers) and the lower part (the three cards) appear one after the other. Top: the pre-training image `img/llm-pretraining.png` (chunk of the internet → data centre → parameters.zip) with its captions (~10TB of text; 6,000 GPUs for 12 days, ~$2M, ~1e24 FLOPS; ~140GB file) and a small note "Numbers for Llama 2 70B". Below: three cards with icons: Frozen (knowledge stops at the training cut-off), Generic (no access to the company's own data), Text only (produces text, takes no action). Combines PXL deck slides 13 and 15.
- **Linked content**:
  - [PXL deck "Agentic AI in Production", slides 13 and 15](https://docs.google.com/presentation/d/16OnOb5z-AYa88YFkt09z9he3psj45-l61xJ3wVDB-AA/edit?slide=id.g3db9eacba3a_0_519#slide=id.g3db9eacba3a_0_519)
  - [Intro to Large Language Models](https://www.youtube.com/watch?v=zjkBMFhNj_g) (Andrej Karpathy)

---

## 22. Calling an LLM

- **Section**: The LLM
- **Title**: Calling an LLM
- **Narrative**:
  - Behind every AI application sits an HTTP call to a model API. The format OpenAI introduced with its Chat Completions API has become the de facto standard: Mistral, DeepSeek, Google Gemini, Ollama, vLLM and most cloud platforms accept the same request. Switching models often means changing only the URL and the model name. `[verify]`
  - The model is still the same token generator: it takes the input text and predicts the next token, again and again. The parameters steer how it picks those tokens and when it stops.
  - Walk through the request:
    - model: which model generates. Bigger models are smarter, smaller ones faster and cheaper.
    - messages: the input text, the prompt.
    - temperature: how much randomness goes into picking the next token. 0 almost always picks the most likely token, which suits facts and extraction. Higher values give more varied, creative text.
    - reasoning_effort: reasoning models first generate hidden thinking tokens before the answer. This parameter sets how much: none, minimal, low, medium, high, xhigh or max. More effort gives better answers on hard problems, but is slower and more expensive, because the thinking tokens are billed as output. The response reports them as reasoning_tokens in the usage. Not every model supports every value, and models that do not reason reject the parameter. Anthropic and Google offer the same control under other names (extended thinking, thinking budget). `[verify]` the Anthropic and Google names.
    - max_completion_tokens: the maximum number of tokens to generate, a cap on cost and latency. For reasoning models the cap includes the thinking tokens.
    - stop: text that ends the generation as soon as it appears, for example a newline.
    - n: generate several answers for the same input, for example three slogans to choose from.
    - stream: send the tokens as soon as they are generated, so the user sees the answer appear.
  - The response holds the generated text, a finish_reason (stop when the model ended by itself, length when it hit max_completion_tokens) and the usage: how many tokens went in and came out. That usage is the bill (slide 29).
  - Reasoning models do not accept every parameter: temperature is often fixed. `[verify]`
- **Visual**: No source line. The blocks appear one after the other: the request, the response, then the parameter table. Left: a code block with an example request to `POST /v1/chat/completions` (OpenAI Chat Completions format) asking for a one-line slogan for a bakery, with `model`, `messages` (one user message), `temperature`, `reasoning_effort` (with the comment "reasoning models only"), `max_completion_tokens`, `stop`, `n` and `stream`, and below it a short response with the generated text, `finish_reason` and `usage`. Right: a compact table explaining each parameter in one line.
- **Linked content**:
  - `[added]` [OpenAI Python SDK: reasoning_effort](https://github.com/openai/openai-python/blob/main/src/openai/types/shared/reasoning_effort.py) and the [reasoning guide](https://developers.openai.com/api/docs/guides/reasoning): supported values
  - `[added]` [OpenAI Chat Completions API reference](https://platform.openai.com/docs/api-reference/chat/create)
  - `[added]` [OpenAI compatibility in the Gemini API](https://ai.google.dev/gemini-api/docs/openai), example of another provider accepting the same format

---

## 23. Limited attention

- **Section**: The LLM
- **Title**: An LLM's attention degrades as its context grows
- **Narrative**:
  - LLMs can't focus on everything at once. They have limited attention, like humans have limited working memory.
  - Humans: performance stays high up to about 3-4 items in working memory, then drops fast (Miller, 1956; Cowan, 2001).
  - LLMs: performance drops by 13.9% to 85% as the context grows, even when the right information is retrieved perfectly. The optimal range sits well below the maximum context window.
  - Consequence: more context is not always better. This is why choosing what goes into the context, context engineering, matters.
- **Visual**: The two images appear one after the other. Two charts side by side: left `img/attention-human.png` (human working memory), right `img/attention-llm.png` (LLM context degradation). Taken over from the PXL deck, slide 40.
- **Linked content**:
  - [PXL deck "Agentic AI in Production", slide 40](https://docs.google.com/presentation/d/16OnOb5z-AYa88YFkt09z9he3psj45-l61xJ3wVDB-AA/edit?slide=id.g3db9eacba3a_0_628#slide=id.g3db9eacba3a_0_628)
  - `[verify]` Du et al., "Context Length Alone Hurts LLM Performance Despite Perfect Retrieval" (arXiv:2510.05381, 2025). The chart says 2024, the arXiv number points to October 2025.
  - Miller (1956), "The Magical Number Seven"; Cowan (2001), "The Magical Number 4"

---

## 24. Reasoning models

- **Section**: The LLM
- **Title**: Reasoning
- **Narrative**:
  - A classic test: a bat and a ball cost $1.10 together, and the bat costs $1 more than the ball. How much is the ball? The intuitive answer is 10 cents, and it is wrong: then the bat would cost $1.10 and the total $1.20. The right answer is 5 cents. Many people, and a model that answers straight away, give the fast wrong answer.
  - Under the hood a reasoning model is still the same token generator. The difference: before the answer, it generates a long chain of thought. It writes out the steps, tries an approach, checks it, notices a mistake and corrects itself. Only then does it write the answer. These thinking tokens are usually hidden from the user or shown as a summary.
  - How it learned this: after pre-training, the model is trained with reinforcement learning on problems with a checkable answer, such as maths and code. Every time the final answer is right, the way of thinking that led to it is rewarded. The model learns by itself to break problems down, to check and to backtrack. OpenAI showed this with o1 (September 2024); DeepSeek published the method openly with R1 (January 2025).
  - More thinking gives better answers on hard problems: performance grows with the amount of compute spent at answer time, not only during training. That is what reasoning_effort controls (slide 22).
  - The price: thinking tokens are billed as output tokens and take time. A reasoning answer can take seconds to minutes and cost many times more than a direct answer.
  - Use it for: maths and logic, code and debugging, planning, analysing long or conflicting documents, and agents that have to decide the next step. Skip it for: lookups, classification, extraction, translation, small talk and anything that has to be fast and cheap at high volume. On simple tasks more thinking does not help, and models can even overthink.
- **Visual**: No source line. A dashed label "To be checked" in the header row. The upper part (the question and the two answers) and the lower part (the three cards) appear one after the other. Two parts.
  - Top: the bat-and-ball question ("A bat and a ball cost $1.10. The bat costs $1 more than the ball. How much is the ball?") answered twice:
    - Direct answer: question → "$0.10", marked wrong.
    - Reasoning model: question → a muted, monospace box of hidden thinking tokens ("ball = x, bat = x + 1 · 2x + 1 = 1.10 · x = 0.05 · check: 0.05 + 1.05 = 1.10 ✓") → "$0.05", marked right.
  - Bottom: three cards with icons:
    - How it learned: reinforcement learning on maths and code with checkable answers rewards the thinking that leads to the right answer.
    - Use for: maths and logic, code and debugging, planning, long documents, agents choosing the next step.
    - Skip for: lookups, classification, extraction, translation, fast high-volume tasks.
- **Linked content**:
  - `[added]` [Learning to reason with LLMs](https://openai.com/index/learning-to-reason-with-llms/), OpenAI (September 2024): o1, reinforcement learning and test-time compute
  - `[added]` [DeepSeek-R1: Incentivizing Reasoning Capability in LLMs via Reinforcement Learning](https://arxiv.org/abs/2501.12948) (January 2025)
  - `[added]` Frederick, "Cognitive Reflection and Decision Making" (2005): the bat-and-ball question

---

## 25. Commercial models

- **Section**: The LLM
- **Title**: Commercial models
- **Narrative**:
  - Commercial (closed) models are only available as a service, through an API (slide 28 shows where). The labs do not disclose their size.
  - Every lab sells its models in tiers. Anthropic, for example: Fable is the flagship, Opus the frontier reasoning model, Sonnet the balanced workhorse, Haiku the fast and cheap one. OpenAI and Google follow the same pattern. The column Best for shows what each tier is good at.
  - Price is per million tokens, and output costs about five times more than input. Between Claude Haiku and Claude Opus the price differs by a factor of 40: the same task can cost 4 cents or 1.60 dollars.
  - The context window is the maximum number of tokens per call. About a million tokens is now standard for the frontier, enough for several books or a large codebase.
  - The frontier tier reasons best on hard problems but is slower and much more expensive. The fast tier is cheap, good for simple, high-volume tasks such as classification, extraction or routing. The balanced tier is the default for most work, including coding and agents.
  - A common pattern: an agent uses a large model to plan and small models for the many simple steps. Picking the smallest tier that does the job well is the biggest cost lever (slide 29).
  - Prices change often and usually go down for the same capability. A test on the own use case is the only reliable comparison.
- **Visual**: A stacked table: one row per model, grouped per company (OpenAI, Anthropic, Google). The company cell (logo from `img/logos/` and name) spans the rows of its tiers. Columns: Company, Tier (coloured pill: Flagship, Frontier, Balanced, Fast), Best for (Flagship: hardest problems; Frontier: complex reasoning, long agent runs; Balanced: coding, agents, everyday work; Fast: classification, extraction, routing), Model, Context window, Input ($ per 1M tokens), Output ($ per 1M tokens). Rows: OpenAI: Frontier GPT-6 Astra (~1M, n/a, n/a), Balanced GPT-6.1 Sol (~1M, $2, $10), Fast GPT-6 Luna (~1M, n/a, n/a). Anthropic: Flagship Claude Fable 5.1 (1M, $10, $50), Frontier Claude Opus 5.5 (1M, $4, $20), Balanced Claude Sonnet 5.5 (1M, $2, $10), Fast Claude Haiku 5.5 (1M, $0.10, $0.50). Google: Frontier Gemini 4 Argon (~1M, n/a, n/a), Balanced Gemini 3.8 Flash (~1M, $0.75, $3.75), Fast Gemini 3.1 Flash-Lite (~1M, $0.25, $1.50). Mistral is not on the slide. Logos from Lobe Icons.
- **Linked content**:
  - `[added]` [Claude API pricing (October 2026)](https://benchlm.ai/anthropic/api-pricing), BenchLM: secondary source for the Claude prices
  - `[added]` [OpenAI, Claude and Gemini API pricing: 197-model index](https://thebriefscript.com/ai-api-price-index/): secondary source for the OpenAI and Gemini prices
  - `[added]` [Every AI Model Family That Matters (October 2026)](https://datalakehousehub.com/blog/ai-model-families-2026/): secondary source for the OpenAI tiers
  - `[added]` [Gemini models explained](https://toloka.ai/blog/gemini-models-explained/), Toloka: secondary source for the Gemini tiers
  - `[added]` [LLM context window sizes in 2026](https://www.maximem.ai/blog/llm-context-window-sizes-2026): secondary source for the context windows
  - Logos: [Lobe Icons](https://github.com/lobehub/lobe-icons) (MIT). The logos are trademarks of their companies.
- **TODO**: `[verify]` every tier name, context window and price against the official model and pricing pages before each session. The prices and context windows come from third-party aggregators, and the context window per tier is mostly assumed from the family. Fill in the n/a prices (GPT-6 Astra, GPT-6 Luna, Gemini 4 Argon). The Haiku 5.5 price holds for prompts up to 100K tokens.

---

## 26. Open-weight and open-source models

- **Section**: The LLM
- **Title**: Open models
- **Narrative**:
  - Open-weight models publish the trained parameters. Anyone can download them and run them on own infrastructure: on premise, in an EU data centre or on a laptop. No data leaves the company, and nobody can change or retire the model.
  - Open weights is not the same as open source. Most open-weight models do not publish their training data or training code, and some licences add limits: Llama, for example, restricts very large companies and certain uses. MIT and Apache 2.0 allow almost everything.
  - The Licence column says which kind of release it is. Open source means the weights come under an open-source licence such as MIT or Apache 2.0. Open weights means the weights are public, but under the vendor's own terms with limits. Even the open-source ones do not publish their training data, so strictly they are open weights too. Fully open models such as OLMo and Apertus also publish data and code, which makes them auditable, but we left them out here because they are smaller and less capable.
  - Memory decides where a model runs. Every parameter has to be loaded, so the estimate is simple: compressed to 4 bits (quantised), a model needs about 0.55 GB per billion parameters, plus extra memory for the context. At full precision (16 bits) that becomes 2 GB per billion parameters.
  - Many large open models are a mixture of experts: only a small part of the parameters (the active parameters) works on each token. That makes them fast, but all parameters still have to fit in memory. The Runs on column translates the memory into hardware: DeepSeek V4-Pro needs a cluster of GPUs, gpt-oss-120b fits on one large GPU, and Gemma, Phi and the small Qwen3 models run on a laptop with Ollama or LM Studio.
  - Alibaba's Qwen family is one of the most used open-weight families, with sizes from under 1B to over 200B parameters. That is why it has three rows: the 235B flagship, the 30B-A3B mixture of experts that has only 3B active parameters, and the small dense models. Chinese and US labs lead in open weights; Mistral is the European option.
  - Open-weight models are usually a few months behind the frontier, but close enough for many tasks.
- **Visual**: No source line, no text below the table. A table with one model per row and the company logo (`img/logos/`) before the model name. Columns: Model, Parameters, Memory needed (4-bit, estimate), Runs on, Context window, Licence (the licence name followed by a pill: purple "Open source" for MIT and Apache 2.0, navy "Open weights" for Llama and Gemma terms). Rows (model | vendor | parameters | memory | runs on | context | licence): DeepSeek V4-Pro | DeepSeek (China) | 1.6T (49B active) | ~900 GB | GPU cluster | 1M | MIT; Mistral Large 3 | Mistral (France) | 675B (41B active) | ~380 GB | multi-GPU server | 256K | Apache 2.0; Qwen3 235B | Alibaba (China) | 235B (22B active) | ~130 GB | two large GPUs | 128K | Apache 2.0; gpt-oss-120b | OpenAI | 117B (5B active) | ~65 GB | one large GPU | 128K | Apache 2.0; Llama 4 Scout | Meta | 109B (17B active) | ~60 GB | one large GPU | 10M | Llama licence, with limits (open weights); Qwen3 30B-A3B | Alibaba (China) | 30B (3B active) | ~17 GB | laptop with 32 GB | 128K | Apache 2.0; Gemma 3 | Google | 1B to 27B | 1 to 16 GB | laptop | 128K | Gemma terms (open weights); Phi-4 | Microsoft | 14B | ~9 GB | laptop | 16K | MIT; Qwen3 0.6B to 14B | Alibaba (China) | 0.6B to 14B | 0.4 to 8 GB | laptop or phone | 32K to 128K | Apache 2.0. OLMo and Apertus are not on the slide. Logos from Lobe Icons.
- **Linked content**:
  - `[added]` [Data Leadership Roundtable (June 2026)](https://hub.knowledge.dataminded.com/sessions/external-session/2026/data-leadership-roundtable/): self-hosting open-weight LLMs on EU infrastructure
  - `[added]` [The Best Open Source LLMs (October 2026)](https://www.morphllm.com/best-open-source-llm): secondary source for the figures
  - Logos: [Lobe Icons](https://github.com/lobehub/lobe-icons) (MIT). The logos are trademarks of their companies.

---

## 27. Models beyond text

- **Section**: The LLM
- **Title**: Specialised models
- **Narrative**:
  - Not every model generates text. Specialised models work with images, video and sound, and they are used the same way: an API call with an input and a few parameters.
  - Image generation: describe an image in text and the model creates it. Diffusion models start from noise and remove it step by step until the image matches the description. FLUX from the German lab Black Forest Labs has open weights.
  - Video generation: the same idea over time. Veo and Sora create short clips with sound from a text prompt or a start image.
  - Speech to text and text to speech: transcribing meetings and calls, or reading text aloud in a natural voice. Whisper is open weight and runs locally.
  - Realtime voice models listen and talk at the same time, without first converting to text, so a conversation feels natural.
  - Embedding models turn text into a vector that captures its meaning, the same vectors as on slide 20. They do not generate anything, but they power search by meaning and RAG (later in this session).
  - System 1 decision models: the newest category. Jev from TypeSafe AI (launched 15 September 2026, founded by former OpenAI researchers) never writes text. It returns a typed decision: a choice, a score or a probability. The name comes from Kahneman's System 1, fast and intuitive thinking, as opposed to the slow System 2 thinking of reasoning models (slide 24). It is meant for the many quick calls around an LLM: routing a request, moderating content, triaging a ticket. TypeSafe claims it is up to 193 times faster and 445 times cheaper than frontier LLMs, but those figures come from the vendor's own tests.
  - The frontier LLMs increasingly do several of these in one model (multimodal): Gemini reads video, GPT generates images. Specialised models are still often better or cheaper for one task.
- **Visual**: No source line. A table with one model type per row and a Phosphor icon before the type. Columns: Type, Input → output, Examples (two per type, short, each with the company logo: `img/logos/openai.svg`, `gemini.svg`, `elevenlabs.svg`), Used for (a few words). Rows (type | input → output | examples | used for): Image generation | Text → image | GPT Image (OpenAI), Nano Banana (Google) | Marketing visuals, mock-ups; Video generation | Text or image → video | Veo (Google), Sora (OpenAI) | Short clips, product demos; Speech to text | Audio → text | Whisper (OpenAI), Scribe (ElevenLabs) | Meeting notes, subtitles; Text to speech | Text → audio | ElevenLabs, OpenAI TTS | Voice-overs, read-aloud; Realtime voice | Audio ↔ audio | Realtime (OpenAI), Gemini Live (Google) | Voice assistants, call centres; Embeddings | Text → vector | text-embedding-3 (OpenAI), Gemini Embedding (Google) | Search by meaning, RAG; System 1 decisions | Text → decision | Jev (TypeSafe AI), no logo | Routing, moderation, triage.
- **Linked content**:
  - `[added]` [What is Jev? TypeSafe's System One AI model explained](https://digitalstrategy-ai.com/2026/09/18/jev-system-one-model) and [Jev and System One models: a semantic if statement for your code](https://www.dsebastien.net/jev-and-system-one-models-a-semantic-if-statement-for-your-code/): secondary sources
  - `[verify]` provider pages of the listed models
- **TODO**: `[verify]` the model names, they change every few months. Jev's speed and cost claims are the vendor's own figures; check TypeSafe AI's own page.

---

## 28. Accessing the models

- **Section**: The LLM
- **Title**: Model inference
- **Narrative**:
  - A model can be reached in several ways. Directly from vendor is the simplest and gets new models and features first.
  - Most companies already have a cloud contract. AWS Bedrock, Azure AI Foundry and Google Vertex AI resell models from several vendors: Claude is available on all three, GPT on Azure, Gemini on Google. The advantage is the existing billing, access control (IAM), private networking and the choice of an EU region. New models and features sometimes arrive there a little later, and prices can differ slightly.
  - Data platforms such as Databricks and Snowflake also host models next to the data, under the governance that is already in place.
  - Routers put hundreds of models behind one API key. OpenRouter is a hosted service; LiteLLM is an open-source proxy a company runs itself to centralise keys, budgets and logging. Useful to compare models and fall back when a provider is down.
  - Open-weight models do not need own GPUs: inference providers such as Groq and Together AI host them and charge per token. Scaleway does the same on European infrastructure, and so do Fireworks, Hugging Face and OVHcloud.
  - Or run them yourself: vLLM on own GPU servers, Ollama on a laptop. Full control, but also full responsibility for scaling and updates.
  - Because most of these routes accept the same OpenAI-style request (slide 22), switching between them often means changing only the URL, the key and the model name.
- **Visual**: No source line. A table with one inference route per row and a Phosphor icon before the route. The Examples column shows each company or technology with its logo (`img/logos/`; LiteLLM has no logo), at most three per row. Columns: Route, Examples, Models, Why choose it. Rows (route | examples | models | why): Directly from vendor | Anthropic, OpenAI, Google Gemini | The vendor's own models | Newest models and features first, simplest setup; Cloud platforms | AWS Bedrock, Azure AI Foundry, Google Vertex AI | Several vendors, plus open-weight models | Existing cloud contract, billing and access control, EU regions, private networking; Data platforms | Databricks, Snowflake Cortex | Several vendors, next to the data | Governance of the data platform, data does not move; Routers | OpenRouter, LiteLLM (self-hosted proxy) | Hundreds of models, one API | Switch, compare and fall back between models with one key; Open-weight hosting | Groq, Together AI, Scaleway (EU) | Open-weight models | Pay per token without own GPUs, often very fast; Self-hosted | vLLM, Ollama | Open-weight models | Full control, no data leaves the company.
- **Linked content**:
  - `[verify]` [AWS Bedrock](https://aws.amazon.com/bedrock/), [Azure AI Foundry](https://azure.microsoft.com/en-us/products/ai-foundry), [Google Vertex AI](https://cloud.google.com/vertex-ai): which labs each platform offers
  - `[added]` [OpenRouter](https://openrouter.ai/) and [LiteLLM](https://github.com/BerriAI/litellm): routers
  - `[added]` [Data Leadership Roundtable (June 2026)](https://hub.knowledge.dataminded.com/sessions/external-session/2026/data-leadership-roundtable/): self-hosting open-weight LLMs on EU infrastructure
  - Logos: [Lobe Icons](https://github.com/lobehub/lobe-icons) (MIT) and [Simple Icons](https://simpleicons.org/) (CC0) for Databricks, Scaleway and OVHcloud. The logos are trademarks of their companies.
- **TODO**: `[verify]` which labs each cloud platform offers, and the EU inference providers.

---

## 29. Pricing models

- **Section**: The LLM
- **Title**: LLM costs
- **Narrative**:
  - There is no single price for AI. How a company pays depends on how it uses it.
  - Pay per token: the API. Every call is billed on what goes in and out (the usage field, slide 22). Input tokens are everything sent, including the full history on every call. Output tokens cost about five times more. Reasoning models also bill their hidden thinking tokens as output. Cached input, a repeated start of the prompt, costs about a tenth. Batch requests that can wait 24 hours get about half off.
  - Subscription per user: the chat apps. Claude Pro and ChatGPT Plus cost about $20 a month. Claude Max costs $100 or $200 for five or twenty times the Pro usage. The limits reset in a rolling five-hour window, with an extra weekly cap. Team and enterprise plans are priced per seat.
  - Seat plus credits: most coding tools. GitHub Copilot costs $10 a month (Pro) or $19 per user (Business). Since June 2026 every seat includes monthly AI credits, consumed at the models' API rates, and extra usage is billed per credit. Before that, Copilot counted premium requests at $0.04 each above the allowance. Cursor's $20 Pro plan includes a $20 credit pool; picking expensive models drains it faster.
  - Per outcome: some customer-service platforms charge only when the AI resolves a conversation (Intercom Fin, Zendesk). Still rare: only about 5% of AI products price this way.
  - Reserved capacity: for large, steady volumes, cloud platforms rent dedicated model capacity for a fixed fee (Bedrock provisioned throughput, Azure PTUs). Only worth it at a high, constant load, roughly above half of the reserved capacity.
  - Own hardware: open-weight models on own or rented GPUs. No per-token price, but the cost of the GPUs, power and people.
  - The real cost is higher than the price. The labs are funded by investors and run at a loss: OpenAI is projected to burn about $14 billion in 2026 (Axios). Subscriptions are subsidised most: according to SemiAnalysis, Claude subscriptions take up 42% of Anthropic's inference compute but bring in only 10% of its revenue, and a fully used ChatGPT Pro subscription can cost OpenAI far more in compute than its price.
  - At the same time, the price for the same capability keeps falling, by 5 to 10 times a year, and some API inference is already profitable. The risk is less in the API price than in flat-rate subscriptions: build a business case that still works if prices go up.
- **Visual**: A dashed label "To be checked" in the header row. A table with one pricing model per row and a Phosphor icon before the name. Columns: Pricing model, How it works, Examples. Rows (pricing model | how it works | examples):
  - Pay per token | Input, output, reasoning and cached tokens, billed per million | Anthropic, OpenAI and Gemini APIs, cloud platforms
  - Subscription per user | Fixed monthly price, with usage limits that reset every few hours | Claude Pro and ChatGPT Plus ($20 per month), Claude Max ($100 or $200 for 5 or 20 times more usage)
  - Seat plus credits | Monthly seat with a pool of credits, extra usage billed at API rates | GitHub Copilot ($10 Pro, $19 Business per user), Cursor ($20 Pro with a $20 credit pool)
  - Per outcome | Pay only when the AI completes the task | Intercom Fin and Zendesk: per conversation the AI resolves
  - Reserved capacity | Fixed hourly or monthly fee for guaranteed throughput | AWS Bedrock provisioned throughput, Azure provisioned throughput units
  - Own hardware | GPU servers bought or rented per hour | Open-weight models with vLLM or Ollama
  - Below the table, a navy callout with a warning icon: "The real cost is higher. OpenAI expects to burn about $14 billion in 2026. Claude subscriptions use 42% of Anthropic's inference compute but bring in 10% of its revenue. Prices can rise once the labs have to make a profit."
- **Linked content**:
  - `[added]` [AI companies like OpenAI, Google cover costs. But not forever.](https://www.axios.com/2026/03/12/ai-models-costs-ipo-pricing), Axios (March 2026): OpenAI's projected $14 billion burn in 2026
  - `[added]` [Anthropic Claude subscription plan provides more value than OpenAI's, study says](https://www.theregister.com/ai-and-ml/2026/10/06/anthropic-claude-subscription-plan-provides-more-value-than-openais-study-says/5301470), The Register (October 2026), citing SemiAnalysis: 42% of compute, 10% of revenue
  - `[added]` [OpenAI and Anthropic cut their LLM prices by up to 80% within a few months](https://minimaxir.com/2026/10/cheap-llms/) (October 2026): falling prices
  - `[added]` [GitHub Copilot pricing, plans and credits](https://benchlm.ai/github-copilot/pricing), BenchLM: Copilot plans and the switch to AI credits
  - `[added]` [Claude pricing plans](https://benchlm.ai/claude/pricing-plans), BenchLM: Pro, Max and Team
  - `[added]` [Cursor pricing in 2026](https://dev.to/rahulxsingh/cursor-pricing-in-2026-hobby-pro-pro-ultra-teams-and-enterprise-plans-explained-4b89), DEV Community: credit pools
  - `[added]` [Outcome-based pricing statistics](https://www.withorb.com/blog/outcome-based-pricing-statistics), Orb: share of outcome-based pricing
  - `[added]` [Provisioned throughput in Amazon Bedrock](https://docs.aws.eu/bedrock/latest/userguide/prov-throughput.html), AWS docs
- **TODO**: `[verify]` all prices and plan details against the official pricing pages (claude.com/pricing, github.com/features/copilot/plans, cursor.com/pricing, openai.com/chatgpt/pricing). The sources are mostly secondary. Check the ChatGPT Plus price, the Copilot AI credit allowances, and the SemiAnalysis figures in the original report. Anthropic's profitability is unclear: Axios reports both a positive margin for 2025 and losses.

---

## 30. Vocabulary

- **Section**: The LLM
- **Title**: Vocabulary
- **Narrative**:
  - A recap of the terms from the last slides, before moving from the model to the systems built around it.
  - Token: the unit the model reads and writes. In English a token is about three quarters of a word; Dutch and code take more tokens per word. Context windows, usage and prices are all counted in tokens.
  - Context window: the maximum number of tokens a model can handle in one call, the instructions, the input and the generated answer together. Today that ranges from about 16K for small models to a million tokens or more for frontier models.
  - Frontier model: one of the most capable models of the moment, from labs like OpenAI, Anthropic and Google. The weights stay closed, so the model is only available through the provider's API or a cloud platform.
  - Open weights model: the trained parameters are published, so the model can be downloaded and run on own infrastructure, for example to keep data inside the EU. Examples: Llama, Mistral, DeepSeek, gpt-oss.
  - SLM (small language model): a model small enough to run on a laptop, phone or edge device. Examples: Gemma, Phi.
- **Visual**: The vocabulary icon `img/vocabulary.png` at the top right, level with the title, as on every vocabulary slide. Below, a simple two-column table (dm-compare) with Term and Definition:
  - Token | A piece of text the model reads and writes, about three quarters of an English word. Usage and prices are counted in tokens.
  - Context window | The maximum number of tokens a model can handle in one call: instructions, input and answer together.
  - Frontier model | One of the most capable models of the moment, such as GPT, Claude or Gemini. Closed, only available through an API.
  - Open weights model | A model whose trained parameters are published, so it can be downloaded and run on own infrastructure.
  - SLM | Small language model: small enough to run on a laptop, phone or edge device.
- **Linked content**:
  - Icon: [Flaticon, icon 8086346](https://www.flaticon.com/free-icon/8086346)

---

## 31. Agents

- **Section**: From LLM to agent
- **Type**: Section divider
- **Visual**: Subtitle "Part 2: from model to agent".

---

## 32. Chatbot: an LLM in a loop

- **Section**: From LLM to agent
- **Title**: From LLM to chatbot
- **Narrative**:
  - The model has no memory. Every API call stands on its own (slide 22). A chatbot creates the illusion of a conversation by keeping the history itself and sending all of it with every new question.
  - Turn 1: Sofie asks what a data product is. The application sends one request with two messages: the system prompt with the instructions and her question. The response is one assistant message. The model can answer this from what it learned in pre-training.
  - Turn 2: she asks "Give an example for a webshop." On its own that question means nothing: an example of what? So the application sends the system prompt, her first question, the first answer and the new question. Only the last message is new; the rest is resent.
  - Watch the prompt tokens: 18 in the first call, 47 in the second. Every turn the list gets longer, so long conversations get slower and more expensive (input tokens, slide 29), and when the list no longer fits in the context window the chatbot starts to forget the start of the conversation.
  - This works because the question only needs general knowledge. As soon as Sofie asks about her own company's data, such as last quarter's revenue, the model cannot know the answer. That needs tools (slide 34).
  - The token counts and the answers are illustrative.
- **Visual**: A simple conversation that the model can answer from its own knowledge (user Sofie, avatar `avatars/person-6.png`) as four rows stacked under each other. Each row appears on its own click and shows a chat message on the left and, at the same time, the matching API request (→) or response (←) on the right, in the OpenAI Chat Completions format of slide 22 but without the extra parameters (only `model` and `messages`, one message per line):
  1. Sofie: "What is a data product?" → request: system message ("You are a helpful assistant.") + user message (highlighted as new).
  2. Bot: "A dataset with a clear owner, documentation and quality guarantees." ← response: the assistant message (highlighted) and usage (prompt_tokens 18, completion_tokens 20).
  3. Sofie: "Give an example for a webshop." → request: system, user Q1 and assistant A1 in grey (resent), user Q2 highlighted as new.
  4. Bot: "An orders data product: all webshop orders in one table, refreshed daily and owned by the sales team." ← response: the assistant message (highlighted) and usage (prompt_tokens 47, completion_tokens 23).
  - New messages are highlighted, resent messages are grey. No legend.

---

## 33. The building blocks of a chatbot

- **Section**: From LLM to agent
- **Title**: Components of a chatbot
- **Narrative**:
  - Every AI application has the same three building blocks. The entry point is where the user asks the question: a chat window, a Slack bot, a button in a product or an API. The LLM is the model behind an API, and it is stateless (slide 22). In between sits the orchestration: the application code that receives the question, builds the message list, calls the model and passes the answer back.
  - The orchestration is also where the conversation lives. As on the previous slide, the context grows every turn: the system prompt, every question and every answer. After turn 3 the list already holds six messages, and all of them go to the LLM again with the next question.
  - After every turn the orchestration stores that message list in memory, for example a database, with one record per session. That stored context is the memory of the conversation.
  - Because of that, a session can be resumed later. When a user reopens an old chat in ChatGPT or Claude, the application loads the stored messages, adds the new question and sends everything to the model again. The model itself never remembered anything.
  - When the context grows too long for the context window, the orchestration has to trim it or summarise the oldest turns. This is short-term memory for one session.
  - This one cannot act yet; tools come on the next two slides.
  - The next slides add the other building blocks of the schema: tools and internal knowledge.
- **Visual**: No source line. The parts appear one after the other: first the entrypoint with the question arrow, then the orchestration with the memory, then the full-context arrow with the LLM, then the card "The context grows every turn", and last the card "Resume a session". Two columns.
  - Left: a schema built from separate elements, after the PXL deck slide "Enterprise Agentic AI is more than just the LLM". Four of its hand-drawn boxes, each a separate image cropped from that slide: Entrypoint (`img/schema-entrypoint.png`), Orchestration with the top-hat figure (`img/schema-orchestration.png`), LLM (`img/schema-llm.png`) and, below the orchestration, Memory with its lock (`img/schema-memory.png`). Arrows drawn on the slide: Entrypoint ⇄ Orchestration ("question", "answer"), Orchestration ⇄ LLM ("full context", "answer"), Orchestration ⇄ Memory ("store", "load"). No background shape.
  - Right: a panel "The context grows every turn" with three stacks of message chips (system, user, assistant) for turn 1 (2 messages), turn 2 (4) and turn 3 (6), and the line "After every turn the orchestration stores the full list in memory, one record per session." Below, a second panel in the same style, with an icon: "Resume a session: load the stored context from memory, add the new question and send it all to the LLM again."
- **Linked content**:
  - [PXL deck "Agentic AI in Production", "Enterprise Agentic AI is more than just the LLM"](https://docs.google.com/presentation/d/16OnOb5z-AYa88YFkt09z9he3psj45-l61xJ3wVDB-AA/edit?slide=id.g3dbd90609e5_1_16#slide=id.g3dbd90609e5_1_16): the full schema with internal knowledge, memory and monitoring

---

## 34. A chatbot with a tool

- **Section**: From LLM to agent
- **Title**: Accessing the outside world
- **Narrative**:
  - Back to Sofie's question from the talk to your data module: net revenue per region last quarter. A bare LLM cannot know this (slide 32). With a tool it can.
  - Step 1: the harness sends her question as before, plus a list of tools the model may use. Here one tool: run_sql, with a name, a description and a JSON schema of its parameters. The model only sees this description, never the database itself.
  - Step 2: the model does not answer. It returns a tool call: run the tool run_sql with this SQL query. The finish_reason tool_calls tells the harness that it has work to do. In the real API the arguments arrive as a JSON string.
  - Step 3: the harness, not the model, runs the query on the sales database and sends a new request: the full history, the tool call and a new message with role tool that holds the result.
  - Step 4: now the model has the numbers in its context and writes the answer for Sofie. Steps 2 and 3 stay invisible to her.
  - This is the key idea of tools: the model only decides which tool to call with which input. The harness executes it, and decides what is allowed: a read-only user, only certain tables, approval before anything is changed.
  - The numbers and the query are illustrative.
- **Visual**: No source line. Four rows stacked under each other, each on its own click, in the same layout as slide 32: a step on the left and the matching API request (→) or response (←) on the right, in the OpenAI Chat Completions format (only `model`, `tools` and `messages`):
  1. Sofie (avatar `avatars/person-6.png`): "What was net revenue per region last quarter, compared to target?" → request with a `tools` list (one function `run_sql`, highlighted), the system message ("You answer questions about sales data.") and her question (highlighted).
  2. Dashed step "LLM, not shown to Sofie: asks to run the tool run_sql with a query." ← response with `tool_calls` (id `call_1`, function `run_sql`, query `SELECT region, SUM(revenue), MAX(target) FROM sales WHERE quarter = '2026-Q3' GROUP BY region`) and `finish_reason: tool_calls`.
  3. Dashed step "Harness, not shown to Sofie: runs the query and sends back the result", with a mini table (Benelux 4.2 / 4.1, France 2.4 / 2.7) → request with the system message, her question and the tool call in grey (resent) and a new `tool` message with the result (highlighted).
  4. Chatbot: "Q3 net revenue: Benelux €4.2M (102% of target), France €2.4M (89%)." ← response with the assistant message (highlighted) and `finish_reason: stop`.
- **Linked content**:
  - `[added]` [OpenAI function calling guide](https://platform.openai.com/docs/guides/function-calling): the tool call and tool message format
  - TTYD outline, slide 5 (Data Consumer): Sofie's question

---

## 35. Tools in the schema

- **Section**: From LLM to agent
- **Title**: Harness and agent
- **Narrative**:
  - The same schema as slide 33, with one new building block on top: tools.
  - The orchestration now sends the model not only the context but also the list of available tools. The model answers with text or with a tool call. On a tool call, the orchestration runs the tool and sends the result back to the model, exactly as on the previous slide.
  - Tools are part of the harness: the harness decides which tools exist, runs them and checks what is allowed.
  - The orchestration together with its tools and memory is the harness: the code around the model. Harness plus LLM is the agent. On the slide the Harness box appears on the first click, the Agent box on the second.
  - Tools give the agent eyes and hands. Eyes to read the world: query a database, search the web, read files. Hands to change it: send an email, update a record, create a ticket, run code.
  - That is what makes an agent agentic: it no longer only talks about the world, it looks things up and acts in it. The next slides show the loop this creates and how tools are connected in a standard way (MCP).
- **Visual**: No source line. After the Harness and Agent frames, the three cards on the right appear one after the other: Eyes, Hands and the navy statement. Two columns.
  - Left: the schema of slide 33 built from the same separate hand-drawn elements, with one new box on top of the orchestration: Tools (`img/schema-tools.png`, an eye and a hand in the same hand-drawn style, drawn for this deck on the empty frame of the LLM box). Arrows: Entrypoint ⇄ Orchestration ("question", "answer"), Tools ⇄ Orchestration ("call", "result"), Orchestration ⇄ Memory ("store", "load"), Orchestration ⇄ LLM ("context + tools", "answer or tool call"). The dashed groups "Harness" (tools, orchestration, memory) and "Agent" (harness + LLM), with thick dashed lines and large labels, appear one by one: Harness on the first click, Agent on the second.
  - Right: three stacked panels: "Eyes: read the world. Query a database, search the web, read files and documents." "Hands: change the world. Send an email, update a CRM record, create a ticket, run code." A navy panel: "Tools make the agent agentic: it no longer only talks, it looks things up and acts."
- **Linked content**:
  - [PXL deck "Agentic AI in Production", "Enterprise Agentic AI is more than just the LLM"](https://docs.google.com/presentation/d/16OnOb5z-AYa88YFkt09z9he3psj45-l61xJ3wVDB-AA/edit?slide=id.g3dbd90609e5_1_16#slide=id.g3dbd90609e5_1_16): the full schema

---

## 36. The agent loop

- **Section**: From LLM to agent
- **Title**: Agentic flow
- **Narrative**:
  - Everything from the previous slides comes together in one sequence of requests and responses, shown with an example.
  - The user asks: "How many orders did we have yesterday?" The server sends the LLM a request with the context and the list of tools (slide 35).
  - The LLM responds with a tool call, run_sql, instead of an answer. The server runs the query, gets 1284 and adds the result to the context.
  - The server sends a second request with the whole context, including the result. This time the LLM responds in text and the harness passes the answer to the user. The loop repeats until the LLM answers in text; coding agents easily run dozens of passes in one turn.
  - Every pass is a full LLM call with the whole context, so cost and time grow with every tool call. That is why harnesses limit the number of steps, summarise long contexts and ask for approval before risky tools. Around this loop sits the session: context is loaded from and stored in memory (slide 33).
- **Visual**: No source line. One sequence diagram (inline SVG) with four lifelines: User, Server, Tool, LLM. No boxes: curly braces above the lifelines group them. A navy brace "Harness" spans Server and Tool, a navy brace "Agent" spans the Harness and the LLM. Everything appears step by step (v-click): first each of the eight arrows in order, then at the end a vertical purple brace "Agent loop" on the right that spans the request, tool call, result and final response arrows (the repeating part), then the Harness brace and finally the Agent brace. All request and response arrows share one style (solid navy). Example: User → Server "How many orders did we have yesterday?"; Server → LLM "Request: context + tools"; LLM → Server "Response: tool call" run_sql("SELECT count(*) FROM orders …"); Server → Tool "Run the tool"; Tool → Server "Result: 1284"; Server → LLM "Request: context + tool result"; LLM → Server "Response: text" "We had 1,284 orders yesterday."; Server → User "Answer to the user".
- **Linked content**:
  - `[added]` [How tool use works](https://platform.claude.com/docs/en/agents-and-tools/tool-use/how-tool-use-works), Claude docs: the agentic loop

---

## 37. Types of tools

- **Section**: From LLM to agent
- **Title**: Tool types
- **Narrative**:
  - Built-in tools come with the model or the harness. Anthropic, for example, publishes bash, a text editor, web search, web fetch, code execution, tool search, a memory tool and computer use. Some run on Anthropic's servers (web search, web fetch, code execution, tool search): the result comes back in the same response. Others run in the application (bash, text editor, memory, computer use): Anthropic defines the schema and trains the model on it, the application executes the call.
  - Tool search matters once an agent has many tools: instead of putting thousands of tool descriptions in the context, the agent searches for the right one and loads only that.
  - Custom tools are own code: a Python function, an internal API. The tool definition is a name, a description and an input schema. Frameworks such as Pydantic AI generate that definition from the function: name, docstring and type hints. The description is what the model reads to decide when to call the tool, so it deserves the same care as a prompt.
  - Tools from MCP servers are built and maintained by the company behind the target system: GitHub, Atlassian, Notion, Databricks, Snowflake and hundreds more. Connect once, and the vendor keeps the tools in line with its own product. The next slide shows how MCP works.
  - MCP tools run with the access of the connected user. Anthropic's docs warn to connect only to servers that are trusted and to review their security practices first.
- **Visual**: No source line. The three panels appear one after the other. Three panels side by side.
  - Built-in tools: "Ready-made by the model provider or the harness. The model is trained to use them well." List: bash (run shell commands), text editor (read and edit files), web search (search with cited sources), web fetch (read a web page or PDF), code execution (run Python in a sandbox), tool search (find the right tool among thousands), memory (save notes across sessions), computer use (click and type on a screen).
  - Custom tools: "Own code, described with a name, a description and an input schema." A code block with a Python function `run_sql(query)` decorated with `@tool` and a docstring, and "The framework turns the function name, the docstring and the type hints into the tool description the model sees."
  - Tools from MCP servers (MCP logo): "Built and maintained by the company behind the target system. Connect once; the vendor keeps the tools up to date." Logo chips (in colour): GitHub, Atlassian, Notion, Databricks, Snowflake. Muted: "Only connect servers from parties that are trusted: their tools run with the user's access."
- **Linked content**:
  - `[added]` [Tool use with Claude](https://platform.claude.com/docs/en/agents-and-tools/tool-use/overview): built-in client and server tools
  - `[added]` [Remote MCP servers](https://platform.claude.com/docs/en/agents-and-tools/remote-mcp-servers): servers maintained by third parties
  - Logos: [Lobe Icons](https://github.com/lobehub/lobe-icons) (MIT) and [Simple Icons](https://simpleicons.org/) (CC0). The logos are trademarks of their companies.
- **TODO**: `[verify]` the list of companies with an official remote MCP server.

---

## 38. MCP servers

- **Section**: From LLM to agent
- **Title**: Model context protocol
- **Narrative**:
  - The problem: every system has its own interface (REST endpoints, SDKs, authentication, pagination), complex and changing with every release. Without a standard every agent builds and maintains an integration with every system (agents × systems). Ideally the vendor, who knows the system best, maintains it once.
  - The Model Context Protocol (MCP) is the open standard for that. Anthropic introduced it in November 2024; Claude, ChatGPT, VS Code, Cursor and many others support it. Each system builds one server, each agent one client (agents + systems).
  - An MCP server offers three primitives. Tools: actions the model can call (model-controlled). Resources: data to read, such as a file or a schema (application-controlled). Prompts: reusable templates the user starts (user-controlled). In practice tools are by far the most used.
  - Example: the Databricks MCP server, run by Databricks, remote over HTTP with OAuth login. Tools such as execute_sql, list_tables and ask_genie, resources for table metadata, prompts such as analyse this table. When Databricks changes its platform, Databricks updates the server and every agent benefits.
  - Alternative: a bash tool, the vendor's CLI (the Databricks CLI) and a skill that explains when and how to use it. Pro: no server to run, nothing in the context until the skill is loaded. Con: needs a shell and the CLI, runs with the user's shell rights, text output instead of typed results. MCP gives typed tools, works where there is no shell (a chat app) and can be hosted by the vendor.
  - Caveat for both: more tools in the context cost tokens, and tools run with the user's access. Connect few, trusted servers.
- **Visual**: No source line. Everything appears step by step (v-click). Panel 1 "The problem": text on the left and two small diagrams on the right: "Without MCP: agents × systems" (3 agents, 3 systems, 9 grey lines) and "With MCP: agents + systems" (3 agents, a purple MCP block, 3 systems). Row of three panels: (2) "An MCP server offers three primitives" with Tools, Resources, Prompts and who controls them; (3) "Example: the Databricks MCP server" with the red Databricks logo and a tools, resources and prompts list; (4) "Alternative: bash tool + CLI + skill" with a `databricks` CLI snippet and a plus/minus line.
- **Linked content**:
  - `[added]` [What is the Model Context Protocol?](https://modelcontextprotocol.io/docs/getting-started/intro) and [Architecture overview](https://modelcontextprotocol.io/docs/learn/architecture), modelcontextprotocol.io: host, client, server, primitives, tools/list and tools/call
  - `[added]` [Databricks: MCP](https://docs.databricks.com/aws/en/generative-ai/mcp/), docs.databricks.com: managed MCP servers
  - `[added]` [Anthropic Academy: Claude with the Anthropic API](https://anthropic.skilljar.com/claude-with-the-anthropic-api/287780), MCP lessons (needs a login, not used as source text)
  - `[added]` [TechEx: MCP 101](https://hub.knowledge.dataminded.com/publications/techex/) (Jonny Daenen, Pierre Crochelet)
  - `[added]` [Building an MCP server for our Data Product Portal](https://medium.com/datamindedbe/from-idea-to-implementation-building-an-mcp-server-for-our-data-product-portal-f130e71c0a21) (Stijn Janssens)
- **TODO**: The storyline is a first draft. `[verify]` the Databricks tool, resource and prompt names (illustrative) and the CLI commands against the Databricks docs.

---

## 39. Databricks MCP in requests and responses

- **Section**: From LLM to agent
- **Title**: MCP flow
- **Narrative**:
  - Same request and response pattern as the agent loop (slide 36), now with an MCP server in it. Two Databricks blocks: the Databricks MCP server is the interface for agents, the SQL warehouse behind it is the platform that runs the query.
  - The user asks how many orders there were yesterday. The server (the part of the harness that talks to the LLM) sends the LLM a request with the context and the tools. The tools came from the MCP server: when the connection started, the MCP client asked tools/list and got a name, a description and an input schema per tool (the tool definitions from slide 35).
  - The LLM responds with a tool call, execute_sql. The model never talks to Databricks: the server sends tools/call to the MCP server, which runs the query on the SQL warehouse and returns the rows as the result. The server adds the result to the context and calls the LLM again, which now responds in text. If the LLM asks for another tool, the loop repeats.
  - Groupings at the end: the harness is the server together with the MCP server, the harness plus the LLM is the agent. The SQL warehouse is outside: it is the system the agent works on.
  - The messages between MCP client and MCP server are JSON-RPC 2.0, over HTTP for a remote server like Databricks' or over standard input and output for a local one.
- **Visual**: No source line. One sequence diagram (inline SVG), each arrow on its own click, all arrows in one style (solid navy). Lifelines from left to right: User, Server (MCP client), Databricks MCP server, LLM, Databricks SQL warehouse (the two Databricks blocks in the red Databricks colour). Arrows: Question "How many orders yesterday?"; Request: context + tools; Response: tool call execute_sql("SELECT count(*) …"); tools/call (Server → MCP server); Run the query (MCP server → SQL warehouse); Rows (1284); Result (1284 orders); Request: context + tool result; Response: text "We had 1,284 orders yesterday."; Answer to the user. At the end two navy curly braces above the lifelines: "Harness" spans Server and MCP server, "Agent" spans the Harness and the LLM (same framing as slide 36). The SQL warehouse stays outside both.
- **Linked content**:
  - `[added]` [Architecture overview](https://modelcontextprotocol.io/docs/learn/architecture), modelcontextprotocol.io: initialize, tools/list and tools/call
  - `[added]` [Databricks: MCP](https://docs.databricks.com/aws/en/generative-ai/mcp/), docs.databricks.com
- **TODO**: `[verify]` the Databricks tool names (illustrative).

---

## 40. An agent changes the world, but its LLM has limits

- **Section**: From LLM to agent
- **Title**: Limitations of the agent
- **Narrative**:
  - Start from the picture: a user interacts with an agent to influence the external world. The user gives a goal and gets an answer. The agent acts on the world (an action: run a query, send an email) and observes the result, which is what tools do (slide 35). The user never touches the world directly.
  - But the LLM inside the agent has limits. Limited attention: the fuller the context window, the worse the answers, even if the right information is in there (slide 23). Frozen: it only knows its training data, up to a cut-off date. Generic: it knows nothing about the company's own data.
  - So what goes into the context is decisive: not too little, or the agent guesses, and not too much, or its attention degrades. Managing that is context engineering, the next slide.
- **Visual**: No source line. Everything appears step by step (v-click). On top, centred: a schema in the style of slide 35 with three hand-drawn pictures in the style of the slide 35 pictures: User (a person pointing), Agent (a friendly robot) and External world (a globe), each in a wobbly rounded frame with a handwritten label (`img/schema-user.png`, `img/schema-agent.png`, `img/schema-world.png`). Arrows "goal" / "answer" between user and agent and "action" / "observation" between agent and world. Below, three cards of equal height next to each other, each on its own click: Limited attention (only the LLM context degradation chart `img/attention-llm.png`, kept small), Frozen and Generic. At the bottom a navy statement: "Context is king."
- **Linked content**:
  - `[added]` [Du et al., Context Length Alone Hurts LLM Performance Despite Perfect Retrieval](https://arxiv.org/abs/2510.05381), arXiv: source of the chart
  - Schema after the [PXL deck "Agentic AI in Production"](https://docs.google.com/presentation/d/16OnOb5z-AYa88YFkt09z9he3psj45-l61xJ3wVDB-AA/edit?slide=id.g3dbd90609e5_1_16#slide=id.g3dbd90609e5_1_16)

---

## 41. Context engineering

- **Section**: From LLM to agent
- **Title**: Context engineering
- **Narrative**:
  - Prompt engineering is wording one instruction well, for a single query. Context engineering is broader: an agent runs many steps, and at every step something decides what goes into the window (system prompt, always-on instructions, tools, the right documents, a history that may be summarised). The window is a finite resource, so the job is to curate it: the smallest set of high-signal tokens that makes the right answer likely (Anthropic).
  - AGENTS.md is the simplest tool: a plain file in the project with the instructions every session needs (build and test commands, style, rules). The harness loads it into the context at the start of every session, so it is always on, for every call. AGENTS.md is the generic, tool-independent name; Claude Code reads CLAUDE.md, the same idea. Keep it short: every line costs tokens on every call. Knowledge needed for only some tasks belongs in a skill (next slide), which loads on demand.
  - Four groups of context engineering options (after Lance Martin), mentioned in the notes only: write (notes, memory files), select (RAG, tool search, MCP, skills), compress (summaries, compaction), isolate (subagents, sandbox).
- **Visual**: No source line. Everything appears step by step (v-click). Top card: two simple diagrams. Prompt engineering (with clear space between the two halves): a prompt box with an arrow to the LLM, "One instruction, one query: word it clearly and give examples". Context engineering: five chips (System prompt, AGENTS.md, Tools, Documents, History) with an arrow "curate" to a dashed "Context window" box holding four chosen chips, with an arrow to the LLM, "Choose what the model sees at every step, as an agent works". Below it a second card "Example: AGENTS.md is always in the context", with three parts side by side: a directory tree of a project in which AGENTS.md is highlighted ("always loaded"), a small AGENTS.md file (build, test, style, rule) and a short explanation (always loaded, CLAUDE.md is the same idea, keep it short). At the bottom a navy statement: "The goal: the smallest set of high-signal tokens that makes the right answer likely." The cards are stacked under each other.
- **Linked content**:
  - `[added]` [AGENTS.md](https://agents.md), the generic instructions file for coding agents
  - `[added]` [AGENTS.md](https://agents.md), the generic instructions file for coding agents
  - `[added]` [Effective context engineering for AI agents](https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents), Anthropic Engineering: context as a finite resource, prompt vs context engineering (figure), just-in-time retrieval, compaction, notes, subagents
  - `[added]` [Context engineering for agents](https://rlancemartin.github.io/2025/06/23/context_engineering), Lance Martin: write, select, compress, isolate
  - [PXL deck "Agentic AI in Production", slide 39](https://docs.google.com/presentation/d/16OnOb5z-AYa88YFkt09z9he3psj45-l61xJ3wVDB-AA/edit?slide=id.g3db9eacba3a_0_676#slide=id.g3db9eacba3a_0_676) and slide 36 (the options)

---

## 42. Skills

- **Section**: From LLM to agent
- **Title**: Skills
- **Narrative**:
  - A tool lets an agent do something; a skill tells it how to do a task well. Anthropic introduced Agent Skills in October 2025 and published them as an open standard in December 2025. Skills are one of the select options of context engineering (slide 41), and the opposite of AGENTS.md: that file is always loaded, a skill loads on demand.
  - A skill is a folder with a SKILL.md file and anything else the task needs. Anthropic's example is a PDF skill. Next to SKILL.md it has forms.md (how to fill in a form), reference.md (all options for merging and splitting), an examples folder with a filled-in form and a scripts folder with two scripts.
  - SKILL.md starts with frontmatter: a name, a description, allowed-tools and user-invocable. allowed-tools lists the tools the skill may use without asking for approval each time (this PDF skill may read files and run its own scripts, nothing else). user-invocable means the user can start the skill as a slash command, /pdf, next to the agent starting it by itself when the request matches the description. In Claude Code the frontmatter can switch either way of starting off.
  - After the frontmatter come the instructions, which refer to the other files in the folder: for a form, read forms.md first and run scripts/fill_form.py, then compare with the example. The agent follows these references only when the task needs them.
  - Progressive disclosure is the key design idea, the same just-in-time principle as in context engineering: load information in layers, only as deep as the task needs. Think of a manual: the table of contents first, then the chapter, then the appendix. Level 1: at start-up only the name and description of every skill go into the system prompt, about 100 tokens each. Level 2: when a request matches, the agent reads the full SKILL.md, under 5,000 tokens. Level 3: it opens the linked files only when the instructions point to them; scripts run without being loaded into the context at all, so the result is consistent and repeatable. The effect: 20 skills cost about 2,000 tokens up front instead of 100,000.
  - Skills turn "how we do things here" into reusable knowledge: the house style for slides, the steps to triage an incident, the review checklist for a pull request. This deck was built with a skill that knows the outline format, the slide theme and the review loop.
  - Skills can contain instructions and code, so a malicious skill is a security risk. Anthropic's advice: install skills only from trusted sources and review the files of any other skill before use.
- **Visual**: No source line. The cards appear one after the other: the skill folder, SKILL.md and "Progressive disclosure", followed by its three levels one by one. Two columns. Left, top: two panels side by side. "A skill is a folder" with a directory tree two levels up from the skill: the project folder `my-project/` with `AGENTS.md` and `.claude/skills/`, then the pdf skill (`SKILL.md`, `forms.md`, `reference.md`, `examples/filled-form.pdf`, `scripts/extract_fields.py`, `scripts/fill_form.py`); panel "SKILL.md" with a longer file: frontmatter (`name`, `description`, `allowed-tools: Read, Bash(python scripts/*)`, `user-invocable: true`) and instructions in four sections (read the text, fill in a form, merge or split files) in which the references to the other files in the folder are highlighted in purple. Right: panel "Progressive disclosure" (layers like a manual, 20 skills cost about 2,000 tokens, not 100,000) and three numbered levels with token sizes (1. name and description, 2. the full SKILL.md, 3. the linked files).
- **Linked content**:
  - `[added]` [Equipping agents for the real world with Agent Skills](https://www.anthropic.com/engineering/equipping-agents-for-the-real-world-with-agent-skills), Anthropic Engineering (October 2025, updated December 2025)
  - `[added]` [Agent Skills for Data Practitioners](https://hub.knowledge.dataminded.com/publications/courses/agent-skills-for-data-practitioners/)
  - `[added]` [TechEx: From prompts to agents, AI agent skills in Claude Code](https://hub.knowledge.dataminded.com/publications/techex/season-2/from-prompts-to-agents-ai-agent-skills-in-claude-code/) (Jesús García Ramírez)
- **TODO**: `[verify]` the frontmatter fields (allowed-tools, user-invocable) and the token numbers against the Claude Code and Agent Skills docs.

---

## 43. Workflows, agents and patterns

- **Section**: From LLM to agent
- **Title**: Chain, route, parallelise or let an agent decide
- **Narrative**:
  - Not every AI system should be a free agent. Anthropic's distinction: workflows orchestrate LLMs and tools through predefined code paths; agents let the LLM direct its own process and tool use. The four patterns below run from the most predictable on the left to the most autonomous on the right.
  - Prompt chaining: a fixed sequence of calls, each working on the output of the previous one, with optional programmatic checks (gates) in between. Example: write an outline, check it against criteria, then write the document. Use it when the task splits cleanly into fixed steps; you trade some speed for accuracy because each call has an easier job.
  - Routing: classify the input first, then send it to a specialised prompt, tool or model. Example: a support bot sends refund questions, technical questions and general questions down different paths, or sends easy questions to a small, cheap model and hard ones to a large model. Use it when the input falls into distinct categories that can be classified reliably, by an LLM or by a classic classifier.
  - Parallelisation: run calls at the same time and combine the results in code. Two variants. Sectioning: split a task into independent parts, for example one call answers the user while another screens the question for unsafe content. Voting: run the same task several times for several opinions, for example several reviewers check code for vulnerabilities and any finding raises a flag. Use it when the parts are independent and speed matters, or when several perspectives raise confidence.
  - Agent: the model chooses its own steps and tools in a loop (slide 36), checks the results from the environment at every step, and pauses for a human at checkpoints or when it is blocked. Example: a coding agent that resolves an issue across many files. Use it for open-ended problems where you cannot predict the number of steps or hard-code a path, and where you can trust the model in a sandboxed, well-guarded environment. The price: higher cost, higher latency and the risk that errors compound over many steps.
  - Two more patterns, mentioned but not drawn. Evaluator and optimiser: one call generates, another reviews against clear criteria, and they loop until the result passes, for example in translation. Orchestrator and subagents: a lead agent splits the task dynamically and hands parts to subagents, each with its own clean context that returns only a summary. The difference with parallelisation is that the lead decides the parts at run time, based on the input. Claude Code uses subagents to explore a codebase or review code.
  - Workflow or agent? Use a workflow when the task is well defined and you want predictability and consistency. Use an agent when you need flexibility and model-driven decisions. Many business processes are best served by a workflow with one or two agent steps inside it. Anthropic's advice: find the simplest solution possible and only increase complexity when it demonstrably improves the outcome. Frameworks help you start, but they can hide the prompts and responses, so understand what they do under the hood.
  - The Anthropic Academy course (Claude with the Anthropic API) has lessons on parallelisation, chaining, routing, agents and tools, environment inspection and workflows versus agents; it needs a login and was not used as source text.
- **Visual**: No source line. A bar on top from "Workflow: the steps are fixed in code. Predictable, testable, cheap." to "Agent: the model chooses. Flexible for open-ended tasks." Below, four cards next to each other, each on its own click, from most predictable to most autonomous: Prompt chaining, Routing, Parallelisation and Agent (highlighted). Each card has an icon, a small diagram (chaining: three LLM calls in a row with checks in between; routing: input, router and three branches Refunds, Technical, General; parallelisation: input split over three calls and combined; agent: LLM and tools with a loop "repeat until the model says it is done") and two short parts: How and Example (the "use when" advice is in the notes only). At the bottom a navy statement: "Start with the simplest pattern that works: often one well-prompted call is enough. Add steps, branches or autonomy only when it measurably helps." Evaluator and optimiser and orchestrator and subagents are only in the notes.
- **Linked content**:
  - `[added]` [Building effective agents](https://www.anthropic.com/engineering/building-effective-agents), Anthropic Engineering: workflows and agents
  - `[added]` [Anthropic Academy: Claude with the Anthropic API](https://anthropic.skilljar.com/claude-with-the-anthropic-api/287796), module "Agents and workflows" (needs a login, only the lesson titles were visible)

---

## 44. The harness landscape

- **Section**: From LLM to agent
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

## 45. Logging

- **Section**: From LLM to agent
- **Title**: An agent improves through tests and user feedback
- **Narrative**:
  - `[added]` An agent is never finished. Prompts, skills, tools and sources keep changing, so we keep measuring. You cannot improve what you cannot measure, and you cannot fix what you do not know is broken. The traces we log for every run (in a tool such as Phoenix) are the raw material for all five steps.
  - `[added]` Step 1, test the sub steps. A good end result is the product of many steps, so test them one by one. Start with retrieval, without the agent: give the search tool a question and check whether the right chunk comes back. If the expected chunk is at rank 2, the reciprocal rank is 0.5. Errors compound: 95% per step over 10 steps gives about 60% end-to-end success.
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

## 46. Vocabulary

- **Section**: From LLM to agent
- **Title**: Vocabulary
- **Narrative**:
  - A recap of the terms from the section on agents, before moving on to what agents are used for.
  - An agent is an LLM in a loop, with tools, that decides its own steps to reach a goal.
  - The harness is the code around the model: orchestration, tools and memory. Harness plus LLM is the agent.
  - A tool is a function the LLM can ask the harness to run: its eyes to read the world and its hands to change it.
  - MCP, the Model Context Protocol, is an open standard for offering tools: a vendor maintains one server that every agent can use.
  - Context engineering is curating what goes into the context window at every step: not too much, not too little.
  - AGENTS.md is a plain file with instructions that is always loaded into the context. Claude Code calls it CLAUDE.md.
  - A skill is a folder with a SKILL.md and linked files that the agent loads in layers, only when a task needs it (progressive disclosure).
  - A subagent is an agent started by another agent to do part of a task in its own clean context.
  - A trace is the record of every LLM call and tool call in a turn, used to debug, measure and audit an agent.
- **Visual**: The vocabulary icon `img/vocabulary.png` at the top right, level with the title, as on every vocabulary slide. Below, a simple two-column table (dm-compare) with Term and Definition:
  - Agent | An LLM in a loop with tools that decides its own steps to reach a goal.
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

## 47. Agentic capabilities

- **Section**: Agentic capabilities
- **Type**: Section divider
- **Visual**: Subtitle "Where agents deliver value today".

---

## 48. Three areas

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

## 49. Why agentic software delivery is a hot topic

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
- **Visual**: No source line. Top: four cards in a row, each on its own click: Fast adopters (developers are tech people and try new tools early), Structured languages (strict syntax and clear conventions), Verifiable outcome (tests, compilers and linters say pass or fail) and Plenty of examples (open-source code, documentation and Stack Overflow in the training data). Bottom, only after the fourth card: the caption "The developer desktop, step by step" (it appears together with the first picture, not before) and five hand-drawn pictures in the style of the slide 35 pictures, with an arrow between them, each on its own click: (1) `img/desk-1-paste.png` Caption "IDE copy paste": a chat window and an editor with a "copy and paste" arrow; (2) `img/desk-2-sidebar.png` Caption "IDE": an editor with a narrow agent panel on the right; (3) `img/desk-3-half.png` Caption "IDE": the agent panel takes half of the window; (4) `img/desk-4-terminal.png` Caption "terminal": a full terminal agent view; (5) `img/desk-5-parallel.png` Caption "terminals": four agent panes in a terminal multiplexer. Below the pictures, each on the same click as its picture: the logos of the tools shown (ChatGPT and VS Code under picture 1, VS Code under pictures 2 and 3, Claude under pictures 4 and 5, plus cmux under picture 5; `img/logos/openai.svg`, `vscode.svg`, `claude.svg`, `cmux.png`), and under the logos a timeline with a dot per picture: Start of ChatGPT, Start of 2024, End of 2024, Mid 2025, Start of 2026. After the last dot the line turns into a dashed line to show the future. `[verify]` the dates.
- **Linked content**:
  - `[added]` [AI-Assisted Coding Workshop](https://hub.knowledge.dataminded.com/publications/courses/ai-assisted-coding-workshop/)
  - `[added]` [Lightning & Breakfast: Development with AI special](https://hub.knowledge.dataminded.com/sessions/facts-and-breakfast/2026/lightning-and-breakfast-development-with-ai-special/)
- **TODO**: `[verify]` the order and the wording of the five desktop steps.

---

## 50. Vibe coding vs full SDLC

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

## 51. What makes talk to your data hard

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

## 52. Text-to-SQL and RAG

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

## 53. Automate business processes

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

## 54. Vocabulary

- **Section**: Agentic capabilities
- **Title**: Vocabulary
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

## 55. Thank you

- **Type**: End
- **Title**: Thank you
