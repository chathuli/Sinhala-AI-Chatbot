# 🇱🇰 Sri Lanka AI Chatbot

A multilingual AI chatbot supporting **Sinhala, Tamil, and English** with Sri Lankan domain knowledge using RAG (Retrieval-Augmented Generation).

## 🎯 Research Gap

**Problem:** While prior research has advanced Sinhala language modeling (SinLlama) and domain-specific chatbots using rule-based approaches, no study has implemented a Retrieval-Augmented Generation (RAG) pipeline grounded in a curated Sri Lankan domain corpus with native multilingual support across Sinhala, Tamil, and English.

**Solution:** This project combines:
- ✅ LLM + RAG architecture
- ✅ Sri Lankan domain knowledge base
- ✅ Native Sinhala, Tamil & English support
- ✅ Deployable web application

## 🚀 Features

- **Multilingual Support**: Automatically detects and responds in Sinhala (සිංහල), Tamil (தமிழ்), or English
- **RAG Architecture**: Uses ChromaDB for efficient document retrieval
- **Sri Lankan Knowledge**: Trained on local government services, university info, and more
- **Modern Tech Stack**: Google Gemini AI + LangChain + Streamlit
- **Easy to Use**: Simple web interface with chat history

## 📁 Project Structure

```
sinhala-ai-chatbot/
├── data/              # Sri Lankan documents (.txt files)
├── vectorstore/       # ChromaDB vector database (auto-generated)
├── app.py            # Streamlit web interface
├── rag.py            # RAG logic with ChromaDB + LangChain
├── detect_lang.py    # Language detection (Sinhala/Tamil/English)
├── requirements.txt  # Python dependencies
├── .env              # API keys (create this)
└── README.md         # This file
```

## 🛠️ Setup Instructions

### 1. Prerequisites

- Python 3.9 or higher
- Internet connection (for downloading models)

### 2. Installation

```bash
# Create virtual environment
python -m venv venv

# Activate virtual environment
# Windows:
venv\Scripts\activate
# Mac/Linux:
source venv/bin/activate

# Install dependencies
pip install -r requirements.txt
```

### 3. Get Gemini API Key

1. Go to [Google AI Studio](https://aistudio.google.com)
2. Sign in with your Google account
3. Click "Get API Key"
4. Copy your API key

### 4. Configure Environment

Create a `.env` file in the project root:

```env
GEMINI_API_KEY=your_api_key_here
```

### 5. Add Documents

Add your Sri Lankan knowledge documents to the `data/` folder as `.txt` files:

- Government services information
- University FAQs
- Local news and information
- Any Sinhala/Tamil/English content

Example sources:
- Sinhala Wikipedia articles
- gov.lk content
- University websites (NSBM, University of Colombo, etc.)
- Sri Lankan government department information

## 🎮 Usage

### Run the Web Application

```bash
streamlit run app.py
```

This will open the chatbot in your browser at `http://localhost:8501`

### Using the Chatbot

1. Click "🚀 Initialize Chatbot" in the sidebar (first time only)
2. Wait for the system to process your documents
3. Type your question in any language:
   - **Sinhala**: ශ්‍රී ලංකාව ගැන කියන්න
   - **Tamil**: இலங்கை பற்றி சொல்லுங்கள்
   - **English**: Tell me about Sri Lanka

The chatbot will automatically detect your language and respond accordingly!

## 🧪 Testing Individual Components

### Test RAG System

```bash
python rag.py
```

### Test Language Detection

```bash
python detect_lang.py
```

## 🔧 Technical Details

### Architecture

- **LLM**: Google Gemini 1.5 Flash
- **Embeddings**: Multilingual MPNET (supports 50+ languages including Sinhala)
- **Vector Database**: ChromaDB
- **Framework**: LangChain
- **UI**: Streamlit
- **Language Detection**: langdetect

### How RAG Works

1. **Document Loading**: Loads .txt files from `data/` folder
2. **Chunking**: Splits documents into 1000-character chunks with 200-character overlap
3. **Embedding**: Converts chunks to vectors using multilingual model
4. **Storage**: Stores vectors in ChromaDB
5. **Retrieval**: Finds top 3 most relevant chunks for each query
6. **Generation**: Gemini generates answer based on retrieved context

## 📊 Example Use Cases

- **Government Services**: "හැඳුනුම්පත් අලුත් කරන්නේ කොහොමද?"
- **University Info**: "NSBM විශ්වවිද්‍යාලයේ පාඨමාලා මොනවද?"
- **Local Information**: "කොළඹ නගරයේ ප්‍රධාන ස්ථාන මොනවද?"
- **Bilingual Queries**: Works seamlessly across all three languages

## 🎓 Research Contribution

This project fills a critical gap in Sri Lankan NLP research by:

1. **First LLM+RAG implementation** for Sinhala domain knowledge
2. **True multilingual support** (not just translation)
3. **Practical deployment** (not just a research prototype)
4. **Open source** for community contribution

## 🤝 Contributing

Contributions welcome! Areas for improvement:

- Add more Sri Lankan domain documents
- Improve language detection accuracy
- Add voice input/output
- Expand to more domains (healthcare, education, etc.)

## 📝 License

MIT License - Feel free to use for academic and commercial purposes

## 👨‍💻 Author

Built with ❤️ for Sri Lanka

## 🙏 Acknowledgments

- Google Gemini AI
- LangChain community
- ChromaDB team
- Hugging Face for multilingual models

---

**Research Statement**: "This project demonstrates the first practical implementation of a Retrieval-Augmented Generation system with native multilingual support for Sinhala, Tamil, and English, grounded in Sri Lankan domain knowledge."
