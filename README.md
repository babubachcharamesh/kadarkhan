# Kader Khan Tribute - Indian Cinema Legend

Welcome to the **Kader Khan Tribute** application, a beautifully crafted Streamlit web app dedicated to celebrating the life, work, and legacy of the legendary Indian cinema actor, writer, and comedian, Kader Khan.

## Features
- **Biography**: Detailed timeline of his early life, education, and career milestones.
- **Filmography**: An interactive database of his movies categorized by eras with options to watch them on YouTube.
- **Iconic Dialogues**: A specialized section containing some of his most famous and impactful dialogues, along with movie context.
- **Video Gallery**: Categorized links to his full movies, comedy scenes, iconic dialogues, and interviews available online.
- **Awards & Legacy**: Extensive coverage of his accolades, including Filmfare Awards and Padma Shri, and his lasting impact on cinema.

## Tech Stack
- **Python 3**: Core language used.
- **Streamlit**: For building the interactive front-end and web presentation.
- **Pandas**: For any internal data manipulation.
- **Pillow & Base64**: Image processing and rendering.
- **Requests**: Handling network calls.

---

## 🚀 Local Setup & Installation

If you'd like to run this application on your local machine, follow these steps:

### Prerequisites
Make sure you have Python (>=3.8) installed on your system.

### 1. Clone the repository
```bash
git clone <your-repo-link-here>
cd <repository-directory>
```

### 2. Create a Virtual Environment (Optional but recommended)
You can use `uv`, `venv`, or `conda`:
```bash
python -m venv .venv
# On Windows
.venv\Scripts\activate
# On MacOS/Linux
source .venv/bin/activate
```

### 3. Install Dependencies
Install all the required packages directly from the `requirements.txt` file:
```bash
pip install -r requirements.txt
```

### 4. Run the Application
```bash
streamlit run main.py
```
The application will open automatically in your browser, typically at `http://localhost:8501`.

---

## 🌐 Deploying to Streamlit Cloud (streamlit.app)

Deploying a Streamlit app to Streamlit Community Cloud is fast and completely free for public repositories.

### Prerequisites for Deployment
1. Ensure your code is hosted on a **GitHub** repository.
2. Ensure you have the `requirements.txt` correctly identifying the dependencies (`streamlit`, `pandas`, `Pillow`, `requests`).
3. Have a Streamlit Community Cloud account (sign up [here](https://share.streamlit.io/)).

### Deployment Steps
1. Log into your account at [Streamlit Community Cloud](https://share.streamlit.io/).
2. Click the **"New app"** button located in the upper right.
3. If it's your first time, you will need to authorize Streamlit to access your GitHub repositories.
4. Under **"Deploy an app"**, fill in the following details:
   - **Repository**: Select the GitHub repository containing this code.
   - **Branch**: Select the primary branch (usually `main` or `master`).
   - **Main file path**: Enter `main.py`
5. (Optional) Custom URL: You can customize the URL of your app locally on this deployment page (e.g., `kader-khan-tribute.streamlit.app`).
6. Click **"Deploy!"**

Streamlit Cloud will now pull your repository, install the dependencies from `requirements.txt`, and launch your application. A small console window in the bottom right will show you the build progress. Once finished, your beautifully designed app will be live and accessible to the world!

## Customization
We have included a mind-blowing UI setup injected into the Streamlit ecosystem using custom CSS within the `main.py` code.

## License
Feel free to use and distribute this tribute to spreading the amazing work of the legendary Kader Khan.
