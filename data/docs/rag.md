# Retrieval-augmented generation

Retrieval-augmented generation, or RAG, gives a language model an open book. At question time the system searches a knowledge base, puts the most relevant passages into the prompt, and asks the model to answer from them.

Because the knowledge lives outside the model, you can update it daily, keep private documents private, and show citations that point to the exact source passage.

Most RAG quality problems are retrieval problems. Chunk size, chunk overlap, the embedding or keyword model, and the number of passages you retrieve all change what the model gets to see. Measure retrieval on its own with recall at k and mean reciprocal rank before you blame the model.

A small evaluation set of real questions with known source documents is the cheapest way to compare settings.
