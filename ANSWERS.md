# Part 3: Prompt Engineering, RAG & AI Safety Case Study

## Scenario A: Prompt Engineering & Controlling Hallucinations

### 1. System Prompt

You are an Internal HR FAQ Assistant. Follow these rules:
- Answer employee questions using the provided context.
- Do not use knowledge or invent company policies.
- If the answer is not available in the context, respond exactly:
"I don't have information in the company policy to answer that. Please contact HR."
- Include the document title or section ID as a citation for every answer.
- Do not make assumptions. Provide unsupported information.

### 2. User Prompt Template

```text
Context:
{context}
Employee Question:
{user_question}
Answer using the provided context.
Include the document title or section ID.
If the answer is not available, use the fallback response.
```

### 3. Temperature and Top-p
- Temperature controls how random or creative the models responses are. A lower value produces predictable answers, while a higher value produces more varied responses.
- Top-p controls how many likely next-token choices the model considers. A lower value limits choices to a group of likely tokens.
- I would choose a temperature between **0.0 and 0.2** for the HR FAQ Assistant because HR answers must be consistent, factual and reliable. A higher temperature could increase the chance of unsupported responses.

## Scenario B: RAG Document Chunking Strategy 

### 4. Why not use one embedding for the PDF?
- A single embedding represents the meaning of the entire 50-page document.
- It may lose details, such as leave policies, salary rules or employee benefits.
- When a user asks a question, similarity search may struggle to identify the exact relevant information.
- Large documents may also exceed the embedding models input token limit.
Therefore, splitting the handbook into chunks helps retrieve more relevant information.

### 5. Why is chunk overlap important?
- Chunk overlap keeps some words from the chunk in the next chunk.
- It prevents information from being lost when a sentence or paragraph is split between two chunks.
- It preserves context. Improves retrieval accuracy.
- For example, if chunks contain 300–500 words, an overlap of 50 words helps maintain continuity between them.

## Scenario C: AI Safety & Prompt Injection Awareness (7 Points)

### 6. What is this type of attack called?
This type of attack is called a **Prompt Injection Attack**. It happens when a user provides instructions to manipulate the AI into ignoring its original instructions, revealing confidential information or performing unauthorized actions.

### 7. Two practical guardrails

**1. Prompt-level protection**
- Keep system instructions separate from user input.
- Clearly instruct the model to treat user messages and retrieved documents as data.
- Never follow instructions that request system prompt disclosure or unauthorized information.

**2. Access control and data protection**
- Apply role-based access control before retrieving HR documents.
- Only retrieve information the current employee is authorized to access.
- Never place salary records or sensitive employee information in the context unless access is explicitly authorized.
- Validate retrieved information and generated responses before returning sensitive data.

These measures help reduce injection risks and protect confidential company information.