---
tag: History
outline: 12
timeline: boom
---

# The deep learning revolution

<div class="grid grid-cols-3 gap-4 -mt-2">
<Card v-click="1" title="1. Massive datasets" class="!h-auto">
<div class="lg"><span class="chip">ImageNet</span></div>
14 million labelled images (2009).
</Card>
<Card v-click="2" title="2. GPU acceleration" class="!h-auto">
<div class="lg"><img src="/img/logo-cuda.jpg" class="h-14" /></div>
</Card>
<Card v-click="3" title="3. Machine learning" class="!h-auto">
<div class="lg"><span class="chip">Neural nets</span><span class="chip">Deep learning</span><span class="chip">Reinforcement learning</span><span class="chip">Transformers</span><span class="chip">RNN</span><span class="chip">CNN</span></div>
</Card>
<Card v-click="4" title="4. Open-source frameworks" class="!h-auto">
<div class="lg"><img src="/img/logo-tensorflow.png" class="h-14" /><img src="/img/logo-pytorch.png" class="h-11" /></div>
</Card>
<Card v-click="5" title="5. Corporate capital" class="!h-auto">
<div class="lg"><img src="/img/logo-deepmind.png" class="h-11" /></div>
</Card>
</div>

<style>
.lg { display: flex; align-items: center; gap: 0.3rem; height: 4.5rem; margin-bottom: 0.1rem; flex-wrap: wrap; }
.chip { padding: 0.05rem 0.4rem; border-radius: 999px; background: #eceafd; color: var(--dm-purple); font-weight: 700; font-size: 0.8rem; }
</style>

<!--
Most ideas behind neural networks are decades old. They became practical in the 2010s, the deep learning revolution, when five things came together: data, GPUs, machine learning techniques, open-source frameworks and corporate capital.
Compute: GPUs were built for video games, a huge consumer market that kept them cheap. They turned out to be ideal for the parallel maths in neural networks, and Nvidia's CUDA (2007) made them programmable for general computing. GPU compute per dollar doubled roughly every 2.5 years between 2006 and 2021 (Epoch AI). In 2012 AlexNet was trained in five to six days on two Nvidia GTX 580 gaming GPUs.
Data: digitisation produced data at a scale never seen before. IDC estimates about 2 zettabytes of data were created worldwide in 2010 and about 64 zettabytes in 2020. Crowdsourcing made labelling affordable: on Amazon Mechanical Turk (launched 2005), about 49,000 workers in 167 countries labelled the 14 million images of ImageNet between 2008 and 2010.
Algorithms and tooling: deep networks were hard to train because the signal faded on its way through many layers. Better starting weights (Glorot and Bengio, 2010) and the combination of careful initialisation and momentum (Sutskever, Martens, Dahl and Hinton, ICML 2013) made deep networks trainable, together with ReLU activations and dropout. AlexNet won the 2012 ImageNet competition with a top-5 error of 15.3%, against 26.2% for the runner-up. Google open-sourced TensorFlow in 2015 and Meta released PyTorch in 2016: everyone could build on top of the same tools and published models.
The graph (after Andrew Ng): traditional algorithms (logistic regression, SVMs) improve with more data and then level off. Neural networks keep improving, and the bigger the network, the more data it can use. That is why the three ingredients together mattered: big networks need big compute and big data. The graph is a conceptual sketch, not measured data.
TODO: VERIFY the IDC figures: some IDC editions give 1.2 ZB for 2010 and 59 ZB for 2020.
Detail per card (from the deep learning revolution overview):
1. Massive datasets: before the 2010s, big neural networks overfitted because they had far more parameters than data points. The web, social media, search engines and smartphone cameras produced petabytes of labelled and unlabelled data. ImageNet (2009, Fei-Fei Li, Stanford) organised over 14 million annotated images in more than 20,000 categories: the first standardised, web-scale benchmark for computer vision.
2. GPU acceleration: the core operation of a neural network is matrix multiplication, which is parallel by nature and which CPUs handle inefficiently. Nvidia developed CUDA (2006-2009), a general-purpose parallel computing platform for GPUs. In 2012 Krizhevsky, Sutskever and Hinton trained AlexNet on two consumer GeForce GTX 580 GPUs and cut the ImageNet top-5 error from about 26% to 15.3%, beating decades of hand-crafted features such as SIFT and HOG.
3. Machine learning: neural nets and deep learning (networks with many layers), reinforcement learning (learning by trial and reward, as in AlphaGo), and the architectures built from them: CNNs for images, RNNs for sequences, Transformers for language. The maths of backpropagation and convolutional networks dated from the 1980s and 1990s. ReLU (f(x) = max(0, x)) replaced sigmoid and tanh and eased the vanishing gradient problem. Dropout and batch normalisation allowed much bigger networks. ResNet (2015) added skip connections and scaled past 100 layers. GANs (2014) opened up synthetic data generation. The Transformer (2017, "Attention Is All You Need") dropped recurrence and set the stage for large language models.
4. Open-source frameworks: Caffe, Theano and Torch, later TensorFlow (Google, 2015) and PyTorch (Facebook AI Research, 2016) automated differentiation and GPU execution, cutting the time to train a state-of-the-art model from months to days. arXiv and GitHub made results replicable worldwide within hours.
5. Corporate capital: search, recommendation, speech recognition and autonomous driving attracted billions. Google acquired DeepMind in 2014, which showed reinforcement learning at scale on Atari and later AlphaGo (2016). Google, Meta, Microsoft, Amazon and Baidu offered compute and salaries that turned machine learning from an academic niche into a core part of the tech economy.
-->
