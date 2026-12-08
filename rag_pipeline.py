
from langchain_google_genai import ChatGoogleGenerativeAI
from dotenv import load_dotenv

load_dotenv()


def retrieve_chunks(vectorstore, question, k=3):
    relevant_chunks = vectorstore.similarity_search(
        question,
        k=k
    )

    return relevant_chunks


def generate_answer(question, relevant_chunks):

    context = "\n\n".join(
        chunk.page_content for chunk in relevant_chunks
    )

    llm = ChatGoogleGenerativeAI(
        model="gemini-3.5-flash-lite"
    )

    prompt = f"""
    Answer the question using only the context below.

    Context:
    {context}

    Question:
    {question}

    If the answer is not available in the context,
    say "The answer is not available in the PDF."
    """

    response = llm.invoke(prompt)

    if isinstance(response.content, list):
        return "\n".join(
        item["text"]
        for item in response.content
        if item.get("type") == "text"
    )

    return response.content
