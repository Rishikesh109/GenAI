import os
import textwrap
import streamlit as st
from transformers import pipeline
import chromadb
from chromadb.utils import embedding_functions

# -------------------------------------------------------------------
# 1. Page Setup
# -------------------------------------------------------------------
st.set_page_config(page_title="RAG Chatbot – Course Knowledge", page_icon="📘")

st.title("📘 RAG Chatbot with Hybrid RAG (Course Knowledge Only)")
st.write(
    "This chatbot answers questions ONLY using your 2 knowledge files.\n"
    "Now using **Hybrid Search = Semantic + Keyword**."
)

# -------------------------------------------------------------------
# 2. Paths
# -------------------------------------------------------------------
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DATA_DIR = os.path.join(BASE_DIR, "data")

KNOWLEDGE_FILE_1 = os.path.join(DATA_DIR, "courses_knowledge.txt")
KNOWLEDGE_FILE_2 = os.path.join(DATA_DIR, "extra_knowledge.txt")

CHROMA_DIR = os.path.join(BASE_DIR, "chroma_db")
COLLECTION_NAME = "course_rag_collection"


# -------------------------------------------------------------------
# 3. Load Knowledge
# -------------------------------------------------------------------
def load_knowledge_text(path: str) -> str:
    with open(path, "r", encoding="utf-8") as f:
        return f.read()


def simple_chunk_text(text: str, max_chars: int = 600):
    paragraphs = [p.strip() for p in text.split("\n\n") if p.strip()]
    chunks = []

    for para in paragraphs:
        if len(para) <= max_chars:
            chunks.append(para)
        else:
            wrapped = textwrap.wrap(para, width=max_chars)
            chunks.extend(wrapped)

    cleaned = []
    for c in chunks:
        c = c.strip()
        if c and c not in cleaned:
            cleaned.append(c)

    return cleaned


# -------------------------------------------------------------------
# 4. Build Chroma Collection
# -------------------------------------------------------------------
@st.cache_resource
def get_chroma_collection():
    embedding_fn = embedding_functions.SentenceTransformerEmbeddingFunction(
        model_name="all-MiniLM-L6-v2"
    )

    client = chromadb.PersistentClient(path=CHROMA_DIR)

    collection = client.get_or_create_collection(
        name=COLLECTION_NAME,
        embedding_function=embedding_fn,
    )

    if collection.count() == 0:
        text1 = load_knowledge_text(KNOWLEDGE_FILE_1)
        text2 = load_knowledge_text(KNOWLEDGE_FILE_2)

        chunks1 = simple_chunk_text(text1)
        chunks2 = simple_chunk_text(text2)

        all_chunks = (
            [(c, "courses_knowledge.txt") for c in chunks1] +
            [(c, "extra_knowledge.txt") for c in chunks2]
        )

        ids = [f"chunk-{i}" for i in range(len(all_chunks))]
        documents = [c[0] for c in all_chunks]
        metadatas = [{"source": c[1]} for c in all_chunks]

        collection.add(documents=documents, ids=ids, metadatas=metadatas)

    return collection


# -------------------------------------------------------------------
# 5. Load Model
# -------------------------------------------------------------------
@st.cache_resource
def load_model():
    return pipeline("text-generation", model="distilgpt2")


# -------------------------------------------------------------------
# 6. HYBRID SEARCH (semantic + keyword)
# -------------------------------------------------------------------
def retrieve_context(query: str, top_k: int = 4):
    collection = get_chroma_collection()

    # Semantic Search
    semantic = collection.query(query_texts=[query], n_results=top_k)
    sem_docs = semantic.get("documents", [[]])[0]
    sem_meta = semantic.get("metadatas", [[]])[0]

    # Keyword Search
    keyword = collection.query(
        query_texts=[query],
        n_results=top_k,
        where_document={"$contains": query.lower()}
    )
    key_docs = keyword.get("documents", [[]])[0]
    key_meta = keyword.get("metadatas", [[]])[0]

    # Merge Unique
    merged = []
    seen = set()

    for d, m in zip(sem_docs, sem_meta):
        if d not in seen:
            merged.append({"text": d, "source": m.get("source", "unknown")})
            seen.add(d)

    for d, m in zip(key_docs, key_meta):
        if d not in seen:
            merged.append({"text": d, "source": m.get("source", "unknown")})
            seen.add(d)

    return merged[:top_k]


# -------------------------------------------------------------------
# 7. Prompt Builder (strict rules)
# -------------------------------------------------------------------
def build_prompt(history, user_msg, used_context):
    lines = []

    lines.append(
        "You are a strict COURSE-ONLY assistant.\n"
        "Use ONLY the provided context.\n"
        "DO NOT give batch info.\n"
        "DO NOT guess.\n"
        "If answer not found, reply EXACTLY: I don't know from this text.\n\n"
        "Context:\n"
    )

    for i, c in enumerate(used_context, start=1):
        lines.append(f"[Chunk {i}] ({c['source']}) {c['text']}\n")

    lines.append("\nConversation:\n")
    for msg in history:
        role = "User" if msg["role"] == "user" else "Bot"
        lines.append(f"{role}: {msg['text']}\n")

    lines.append(f"User: {user_msg}\nBot:")

    return "\n".join(lines)


# -------------------------------------------------------------------
# 8. Generate Reply
# -------------------------------------------------------------------
def generate_reply(history, user_msg, used_context, generator):
    prompt = build_prompt(history, user_msg, used_context)

    result = generator(prompt, do_sample=False, max_new_tokens=120)
    full = result[0]["generated_text"]

    if "Bot:" in full:
        reply = full.split("Bot:")[-1].strip()
    else:
        reply = full.strip()

    for s in ["User:", "Bot:"]:
        if s in reply:
            reply = reply.split(s)[0].strip()

    return reply or "I don't know from this text."


# -------------------------------------------------------------------
# 9. Session State
# -------------------------------------------------------------------
if "messages" not in st.session_state:
    st.session_state["messages"] = [
        {"role": "bot", "text": "Hello! Ask me anything about courses."}
    ]

if "last_used_context" not in st.session_state:
    st.session_state["last_used_context"] = []


# -------------------------------------------------------------------
# 10. Sidebar
# -------------------------------------------------------------------
st.sidebar.header("⚙️ Controls")

if st.sidebar.button("🧹 Clear Chat"):
    st.session_state["messages"] = [
        {"role": "bot", "text": "Chat cleared. Ask again!"}
    ]
    st.session_state["last_used_context"] = []
    st.rerun()


# -------------------------------------------------------------------
# 11. Load Model
# -------------------------------------------------------------------
generator = load_model()


# -------------------------------------------------------------------
# 12. Display Conversation
# -------------------------------------------------------------------
st.subheader("💬 Conversation")

for msg in st.session_state["messages"]:
    bg = "#e3f2fd" if msg["role"] == "user" else "#f1f8e9"
    role = "You" if msg["role"] == "user" else "Bot"

    st.markdown(
        f"""
<div style="background:{bg};padding:8px;border-radius:8px;margin-bottom:6px;">
<b>{role}:</b> {msg['text']}
</div>
""",
        unsafe_allow_html=True,
    )


# -------------------------------------------------------------------
# 13. Input Box
# -------------------------------------------------------------------
st.subheader("✉️ Ask about a Course")

with st.form("chat_form", clear_on_submit=True):
    user_input = st.text_input("Type your question:", "")
    submitted = st.form_submit_button("Send")

if submitted and user_input.strip():
    q = user_input.strip()

    with st.spinner("Retrieving context..."):
        used_context = retrieve_context(q)

    with st.spinner("Generating answer..."):
        reply = generate_reply(st.session_state["messages"], q, used_context, generator)

    st.session_state["messages"].append({"role": "user", "text": q})
    st.session_state["messages"].append({"role": "bot", "text": reply})
    st.session_state["last_used_context"] = used_context

    st.rerun()


# -------------------------------------------------------------------
# 14. Show Context
# -------------------------------------------------------------------
if st.session_state["last_used_context"]:
    with st.expander("📚 Context used"):
        for i, c in enumerate(st.session_state["last_used_context"], start=1):
            st.markdown(f"**Chunk {i}** ({c['source']}): {c['text']}")
