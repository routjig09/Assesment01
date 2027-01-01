 Assignment 2

1. Self-rating
(A = code independently, B = code under supervision, C = little or no understanding)

LLM: B
Deep Learning: B
AI: B
ML: B

2. Architecture of an LLM chatbot
1. Chat interface: the user types a question.
2. Backend API:handles login, limits and requests.
3. Conversation memory: stores earlier messages.
4. Retrieval (RAG): documents are split into chunks, turned into embeddings and stored in a vector database. The closest chunks to the question are fetched.
5. Prompt builder: combines instructions, history, chunks and the question.
6. LLM:generates the answer.
7. Safety and monitoring: filters bad input or output, and logs errors, cost and quality.

3. Vector databases
A vector database stores embeddings (lists of numbers representing meaning) and finds the most similar ones. This allows search by meaning, not only exact words.

Problem: a chatbot that answers students' questions from about 10,000 pieces of college documents.

Choice: PostgreSQL with pgvector. The data is small, normal data and vectors stay in one database, SQL filters work with vector search, and it needs no separate service. For hundreds of millions of vectors or very heavy traffic, I would compare it with a dedicated database such as Milvus or Qdrant.