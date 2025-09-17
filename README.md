# 📝 AI Grammar Corrector

An AI-powered web application built with **Streamlit** and **Hugging Face Transformers** to correct grammar mistakes in English sentences and paragraphs.  
It automatically highlights changes, provides side-by-side comparison, and allows users to choose the best model for short or long text.

---

## 🚀 Features

- ✍️ **Grammar Correction** – Fix grammar issues in sentences and paragraphs.  
- 🔍 **Highlighted Changes** – Shows the corrected words with color-coded highlights.  
- 📊 **Comparison View** – Displays Original vs Corrected text side-by-side.  
- 🌗 **Theme Toggle** – Switch between Light and Dark mode.  
- 🤖 **Smart Model Selection** –  
  - *Small Model*: Fast, best for short sentences.  
  - *Large Model*: More accurate, best for long paragraphs.  
  - *Auto*: Automatically picks based on text length.  

---

## 🛠️ Tech Stack

- **Python** 
- **Streamlit** (Frontend + UI)  
- **Hugging Face Transformers**  (Grammar correction models)  
- **difflib** (To highlight text differences)  

---

## 📂 Project Structure

```bash
AI_Grammar_Corrector/
│── app.py               # Main Streamlit app
│── requirements.txt     # Dependencies
│── README.md            # Project documentation
│── .gitignore           # Ignore venv, cache files etc.
```


---

## ⚙️ Installation & Setup

1. **Clone the repo**
   ```bash
   git clone https://github.com/niyatipatel2005/AI_Grammar_Corrector.git
   cd AI_Grammar_Corrector
   ```

2. **Create virtual environment**
   ```bash
    python -m venv venv
    venv\Scripts\activate     # On Windows
    source venv/bin/activate  # On Mac/Linux
   ```

3.  **Install dependencies**
    ```bash
    pip install -r requirements.txt
    ```
    
4.  **Run the app**
    ```bash
    streamlit run app.py
    ```

## Dashboard Screenshot

![Dashboard UI](images/dashboard.jpg)

##  How It Works

- Enter your text in the input box.
- Select a model (Small, Large, or Auto).
- Click Correct Grammar.
- Compare the Original vs Corrected text.
- View highlighted differences for easy understanding.

## Authors

* Niyati Patel  -  https://github.com/niyatipatel2005


## License

This project is licensed under the [NAME HERE] License - see the LICENSE.md file for details
