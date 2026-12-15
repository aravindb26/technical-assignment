# Assignment 2: AI, ML and LLM

## 1. How I rate my skills

A: I can code independently. B: I can code under supervision. C: I have little or no understanding.

1. LLM: B
2. Deep Learning: C
3. AI: B
4. Machine Learning: C

My main area of experience is cybersecurity. I am still learning more about AI, LLMs and machine learning.

## 2. Main components of an LLM chatbot

1. Frontend: Allows users to ask questions.
2. Backend: Processes requests and calls the LLM.
3. LLM: Generates responses.
4. Database: Stores conversation history.
5. Embedding model and vector database: Convert text into vectors and retrieve relevant information.
6. Security: Protects data and prevents unauthorised access.

I would start with a simple chat interface and a Python backend. When a user asks a question, the backend retrieves any relevant information and sends it to the LLM. The answer is then shown to the user.

## 3. Vector databases and my choice

A vector database stores numerical representations of data called embeddings. This helps find information with a similar meaning, even if the words are different. For example, a search for a forgotten password could return information about account recovery.

I would use Qdrant to build a chatbot that explains security vulnerabilities and how to fix them. I chose Qdrant because it is open source, works with Python and can run locally. It can find relevant security documents based on the meaning of a question.

[Qdrant documentation](https://qdrant.tech/documentation/)
