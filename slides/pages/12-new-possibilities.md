---
tag: History
outline: 12
timeline: boom
source: 'Schema after <a href="https://www.slideshare.net/slideshow/machine-learning-introduction-to-convolutional-neural-networks/80181738">Machine learning: introduction to convolutional neural networks</a>. Images: cat (Alvesgaspar, CC BY-SA 3.0), dog (CC BY-SA 3.0), Wikimedia Commons'
---


# New possibilities

<div class="grid grid-cols-3 gap-5 mt-2 items-center">
<div v-click="1" class="grid grid-cols-2 gap-2">
<div><img src="/img/cat.jpg" class="w-full h-26 object-cover rounded-lg" alt="A cat"><div class="text-xs font-bold text-center mt-1">cat</div></div>
<div><img src="/img/dog.jpg" class="w-full h-26 object-cover rounded-lg" alt="A dog"><div class="text-xs font-bold text-center mt-1">dog</div></div>
</div>
<div v-click="2">
<div class="text-xs font-bold mb-1">What the computer sees</div>
<div class="grid grid-cols-6 text-[0.6rem] font-mono h-22 rounded overflow-hidden"><div class="flex items-center justify-center" style="background: rgb(37,37,37); color: #fff">37</div><div class="flex items-center justify-center" style="background: rgb(58,58,58); color: #fff">58</div><div class="flex items-center justify-center" style="background: rgb(60,60,60); color: #fff">60</div><div class="flex items-center justify-center" style="background: rgb(62,62,62); color: #fff">62</div><div class="flex items-center justify-center" style="background: rgb(84,84,84); color: #fff">84</div><div class="flex items-center justify-center" style="background: rgb(144,144,144); color: #080635">144</div><div class="flex items-center justify-center" style="background: rgb(41,41,41); color: #fff">41</div><div class="flex items-center justify-center" style="background: rgb(102,102,102); color: #fff">102</div><div class="flex items-center justify-center" style="background: rgb(95,95,95); color: #fff">95</div><div class="flex items-center justify-center" style="background: rgb(110,110,110); color: #080635">110</div><div class="flex items-center justify-center" style="background: rgb(94,94,94); color: #fff">94</div><div class="flex items-center justify-center" style="background: rgb(88,88,88); color: #fff">88</div><div class="flex items-center justify-center" style="background: rgb(28,28,28); color: #fff">28</div><div class="flex items-center justify-center" style="background: rgb(75,75,75); color: #fff">75</div><div class="flex items-center justify-center" style="background: rgb(110,110,110); color: #080635">110</div><div class="flex items-center justify-center" style="background: rgb(52,52,52); color: #fff">52</div><div class="flex items-center justify-center" style="background: rgb(117,117,117); color: #080635">117</div><div class="flex items-center justify-center" style="background: rgb(43,43,43); color: #fff">43</div><div class="flex items-center justify-center" style="background: rgb(6,6,6); color: #fff">6</div><div class="flex items-center justify-center" style="background: rgb(63,63,63); color: #fff">63</div><div class="flex items-center justify-center" style="background: rgb(79,79,79); color: #fff">79</div><div class="flex items-center justify-center" style="background: rgb(134,134,134); color: #080635">134</div><div class="flex items-center justify-center" style="background: rgb(89,89,89); color: #fff">89</div><div class="flex items-center justify-center" style="background: rgb(103,103,103); color: #fff">103</div><div class="flex items-center justify-center" style="background: rgb(18,18,18); color: #fff">18</div><div class="flex items-center justify-center" style="background: rgb(63,63,63); color: #fff">63</div><div class="flex items-center justify-center" style="background: rgb(127,127,127); color: #080635">127</div><div class="flex items-center justify-center" style="background: rgb(144,144,144); color: #080635">144</div><div class="flex items-center justify-center" style="background: rgb(93,93,93); color: #fff">93</div><div class="flex items-center justify-center" style="background: rgb(125,125,125); color: #080635">125</div></div>
<div class="text-[0.65rem] dm-muted mt-1">674 × 900 pixels × 3 colours = 1.8 million numbers</div>
</div>
<div v-click="3" class="p-3 rounded-xl text-xs" style="background: var(--dm-card); border: 1px solid var(--dm-card-border)">
<code class="line-through text-[0.65rem]">if pixel[180, 300] &lt; 50 and pixel[186, 306] &gt; 90: animal = "cat"</code>
<div class="dm-muted mt-2">Move the cat ten pixels or change the light, and the rule breaks.</div>
</div>
</div>

<img v-click="4" src="/img/cnn-cat-dog.png" class="w-full h-42 object-contain mt-4" alt="Pixels go through convolution, pooling and a neural network, which outputs cat or dog">
<div v-click="4" class="text-xs dm-muted text-center">Machine learning: the network learns which pixel patterns mean cat or dog from thousands of labelled photos</div>

<!--
Some problems can't be solved with exact logic at all. Try telling a cat from a dog in a photo.
To a computer a photo is a grid of numbers. This cat photo is 674 × 900 pixels, each with a red, green and blue value between 0 and 255: about 1.8 million numbers. The grid on the slide shows a few grey values from the cat's face.
A rule would have to say something like "if pixel (180, 300) is darker than 50 and pixel (186, 306) is brighter than 90, it's a cat". Move the cat ten pixels, change the light, the angle or the breed, and every pixel changes. Nobody can write these rules.
Machine learning learns them instead. A convolutional neural network (CNN) looks at small patches of pixels. The first layers learn to detect edges, the next layers combine them into shapes such as ears, eyes and whiskers. Pooling shrinks the picture while keeping what matters. A final neural network turns those features into a probability per class: for example 92% cat, 8% dog.
It learns all of this from thousands of labelled photos. Nobody tells it what an ear looks like. The same approach works for speech, handwriting and translation.
-->
