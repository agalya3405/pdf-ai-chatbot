from ingest import load_pdf, split_documents, create_vectorstore
from rag_pipeline import retrieve_chunks, generate_answer

# Step 1: Load PDF
documents = load_pdf("data/sample.pdf")
print("PDF loaded successfully!")
print("Total pages:", len(documents))

# Step 2: Split into chunks
chunks = split_documents(documents)
print("Total chunks:", len(chunks))

# Step 3: Create FAISS vectorstore
vectorstore = create_vectorstore(chunks)
print("Embeddings created and stored in FAISS!")

# Step 4: Retrieve relevant chunks
question = "What is the objective of this internship?"

relevant_chunks = retrieve_chunks(vectorstore, question)

print("\nRetrieved chunks:")
for chunk in relevant_chunks:
    print(chunk.page_content)
    print("--------------------")

# Step 5: Generate answer using Gemini
answer = generate_answer(question, relevant_chunks)

print("\nChatbot Answer:")
print(answer)