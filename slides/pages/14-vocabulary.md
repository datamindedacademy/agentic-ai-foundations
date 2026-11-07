---
tag: Intermezzo
outline: 14
timeline: boom
source: 'Icon: <a href="https://www.flaticon.com/free-icon/8086346">Flaticon</a>'
---


# Intermezzo: vocabulary

<img src="/img/vocabulary.png" class="absolute h-16" style="top: 1.4rem; right: 3.5rem" alt="Vocabulary icon: a book with an A-Z speech bubble">

<div class="mt-2 flex justify-center" style="zoom: 1.5">

```mermaid
---
config:
  theme: base
  look: handDrawn
  flowchart:
    wrappingWidth: 560
    padding: 24
    nodeSpacing: 20
    rankSpacing: 22
  themeVariables:
    fontFamily: DM Sans, Arial, sans-serif
    fontSize: 15px
    primaryColor: "#e5e6ff"
    primaryBorderColor: "#543edc"
    primaryTextColor: "#080635"
    lineColor: "#080635"
---
flowchart TB
  AI["<b>Artificial intelligence</b>: computers doing tasks that need human intelligence&nbsp;"]
  ML["<b>Machine learning</b>: learns the rules from examples&nbsp;"]
  SL["<b>Supervised learning</b>&nbsp;<br/>examples come with the answer&nbsp;<br/><i>Titanic, cat and dog</i>&nbsp;"]
  UL["<b>Unsupervised learning</b>&nbsp;<br/>no answers, finds patterns&nbsp;<br/><i>Customer groups, word2vec</i>&nbsp;"]
  RL["<b>Reinforcement learning</b>&nbsp;<br/>learns from rewards&nbsp;<br/><i>AlphaGo</i>&nbsp;"]
  NN["<b>Neural network</b>: layers of neurons, trained in any of these ways&nbsp;"]
  GEN["<b>Generative AI</b>: neural networks that create text, images or code&nbsp;"]
  AI --> ML
  ML --> SL & UL & RL
  SL & UL & RL --> NN
  NN --> GEN
  classDef hi fill:#543edc,stroke:#36288f,color:#ffffff
  class GEN hi
```

</div>

<!--
Three words that are used interchangeably in the news, but mean different things. Each one sits inside the previous one.
Artificial intelligence (AI): the broad field of making computers do tasks that normally need human intelligence. It includes the rule-based systems from the 1950s to the 1990s, such as expert systems and Deep Blue.
Machine learning (ML): AI that learns the rules from examples instead of having them programmed, like the Titanic model. Deep learning, the neural networks behind the cat and dog example, is part of machine learning.
Generative AI creates new content, such as text, images or code. Large language models are its text branch.
Large language model (LLM): a deep learning model with billions of parameters, trained on huge amounts of text to predict the next word. GPT, Claude and Gemini are LLMs. ChatGPT is an application built on top of one.
From here on, the session is about LLMs and the systems built around them.
VERIFY: the Flaticon licence requires attribution to the author.
-->
