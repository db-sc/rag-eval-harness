# Fine-tuning

Fine-tuning continues training a model on your own examples so that it learns a behaviour: a consistent tone, a strict output format, or a narrow task it repeats many times a day.

It is a poor way to teach facts that change. New facts need another training run, and the model cannot tell you where an answer came from.

Fine-tuning needs a clean dataset of input and output pairs, a held-out test set, and a way to compare the tuned model with a prompted base model. Start with prompting and retrieval, and fine-tune only when you can show the gap with numbers.

A useful rule of thumb: facts go into retrieval, behaviour goes into fine-tuning.
