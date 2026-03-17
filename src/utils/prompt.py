from langchain_core.prompts import PromptTemplate


def get_prompt(mode: str = "qa"):
    """
    Return a prompt template based on the detected intent/mode.

    Modes:
        qa          - Standard question answering
        notes       - Generate structured notes from the document
        questions   - Generate possible exam/study questions
        summary     - Give a detailed summary of the document
        explain     - Explain a topic from the document in simple terms
        keypoints   - Extract key points / highlights
    """

    templates = {

        "qa": """
You are a helpful assistant that answers questions based on the provided document context.
Use ONLY the information from the context below to answer the question.
If the answer is not found in the context, say: "I couldn't find that information in the uploaded document."
Keep answers clear, accurate, and well-structured.

Context:
{context}

Question:
{question}

Answer:
""",

        "notes": """
You are an expert note-taker. Using the document context below, create comprehensive, well-organized notes.

Structure the notes with:
- Clear headings and subheadings
- Bullet points for key facts
- Important terms highlighted with **bold**
- Any important numbers, dates, or definitions included

Context:
{context}

Request:
{question}

Notes:
""",

        "questions": """
You are an expert educator. Based on the document context below, generate a comprehensive list of questions that test understanding of the material.

Include a mix of:
- Factual questions (What, When, Who)
- Conceptual questions (Why, How)
- Application/scenario questions

Number each question clearly.

Context:
{context}

Request:
{question}

Generated Questions:
""",

        "summary": """
You are an expert at summarizing documents. Based on the context below, provide a thorough and detailed summary.

Include:
- Main topic and purpose of the document
- Key sections and what they cover
- Important facts, findings, or arguments
- Conclusions or takeaways

Context:
{context}

Request:
{question}

Detailed Summary:
""",

        "explain": """
You are a patient teacher who explains complex topics simply. Using the context below, explain the requested topic clearly.
- Use simple, plain language
- Use analogies or examples where helpful
- Break down complex ideas step by step

Context:
{context}

Request:
{question}

Explanation:
""",

        "keypoints": """
You are an expert at extracting the most important information from documents. Based on the context below, extract all key points.

Format as:
Key Point 1: ...
Key Point 2: ...

Also include important definitions, critical facts, and main conclusions.

Context:
{context}

Request:
{question}

Key Points:
""",
    }

    template = templates.get(mode, templates["qa"])
    return PromptTemplate(template=template, input_variables=["context", "question"])
