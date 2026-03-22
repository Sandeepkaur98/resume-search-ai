AI Resume Semantic Search System

📌 Project Overview

The AI Resume Semantic Search System is a web-based application that helps recruiters efficiently find the most relevant candidates from a collection of resumes using Artificial Intelligence.

Unlike traditional keyword-based search, this system understands the meaning and context of queries and resumes using embeddings and semantic similarity.

---

❗ Problem Statement

Recruiters often spend a significant amount of time manually reviewing resumes.
Traditional filtering methods rely on keyword matching, which:

- Miss relevant candidates due to different wording
- Return inaccurate results
- Increase hiring time and effort

---

💡 Solution

This project solves the problem by implementing semantic search using AI embeddings.

- Converts resumes into numerical vector representations (embeddings)
- Converts user queries into embeddings
- Uses similarity comparison to find the most relevant resumes

---

🚀 Features

- Upload multiple resumes in PDF format
- Extract text automatically from resumes
- Convert resume content into embeddings
- Perform intelligent search using natural language queries
- Display top matching resumes with similarity score

---

🧠 How It Works

Step 1: Resume Upload

Users upload resumes in PDF format.

Step 2: Text Extraction

Text is extracted from each PDF file.

Step 3: Embedding Generation

The extracted text is converted into embeddings using a pre-trained NLP model.

Step 4: Storage

Embeddings are stored in an in-memory vector structure.

Step 5: Query Processing

User enters a search query (e.g., "Python Developer").

Step 6: Semantic Matching

The system compares query embedding with stored resume embeddings using cosine similarity.

Step 7: Results

Top matching resumes are displayed along with similarity scores.

---

🛠️ Tech Stack

- Python – Core programming
- Streamlit – Web interface
- Sentence Transformers – Embedding generation
- NumPy – Vector similarity computation
- PyPDF – PDF text extraction

---

⚙️ Installation & Setup

Step 1: Install dependencies

pip install -r requirements.txt

Step 2: Run the application

python -m streamlit run app.py

---

🔍 Example Queries

- Python Developer
- Machine Learning Engineer
- Data Analyst
- Web Developer

---

🎯 Output

The system displays:

- Resume file name
- Similarity score (relevance)

---

📈 Future Enhancements

- Persistent database storage
- Resume ranking based on experience
- Skill extraction and filtering
- Chatbot-based candidate analysis (RAG)
- Deployment on cloud platforms

---

📌 Conclusion

This project demonstrates how AI and vector-based search can significantly improve the efficiency and accuracy of resume screening, making the hiring process faster and smarter.

---

👩‍💻 Author

Sandeep Kaur
