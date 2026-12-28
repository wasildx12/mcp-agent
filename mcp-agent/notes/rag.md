# Retrieval-augmented generation

- Start with a chunk size around 500 tokens; compare sizes from 300-800 tokens on the evaluation set.
- Keep chunk overlap modest, usually 50-100 tokens, so boundary context is not lost.
- Return the source and page or section with every retrieved passage.
- Retrieve three to five passages first; increase top-k only when evaluation shows recall gaps.
- Tell the model to say when the retrieved context does not support an answer.
