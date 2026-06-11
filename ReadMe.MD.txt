# Smart AI Code Reviewer

An AI-powered code review application built with Streamlit and Google Gemini. This tool helps developers analyze Python code, identify bugs, receive improvement suggestions, generate documentation, and create test cases automatically.

## Features

* Automated Code Review
* Bug Detection
* Code Improvement Suggestions
* Documentation Generation
* Test Case Generation
* Powered by Google Gemini AI
* Simple and User-Friendly Interface

## Technology Stack

* Python
* Streamlit
* Google Gemini API
* python-dotenv

## Project Structure

```text
Smart-AI-Code-Reviewer/
│
├── app.py
├── .env
├── requirements.txt
└── README.md
```

## Installation

Clone the repository:

```bash
git clone https://github.com/YOUR_USERNAME/Smart-AI-Code-Reviewer.git
cd Smart-AI-Code-Reviewer
```

Install dependencies:

```bash
pip install -r requirements.txt
```

Create a `.env` file and add your Gemini API key:

```env
GEMINI_API_KEY=YOUR_API_KEY_HERE
```

## Run the Application

```bash
streamlit run app.py
```

## How It Works

1. Paste Python code into the text area.
2. Click **Analyze Code**.
3. The application sends the code to Google Gemini.
4. Gemini analyzes the code and returns:

   * Bugs
   * Improvements
   * Documentation
   * Test Cases
5. Results are displayed in the Streamlit interface.

## Example Use Cases

* Code Reviews
* Learning Python Best Practices
* Debugging Assistance
* Documentation Generation
* Test Case Creation

## Future Enhancements

* Multi-language support
* Code complexity analysis
* Security vulnerability scanning
* Downloadable reports
* GitHub integration

## Author

Developed as an AI-assisted software engineering project using Streamlit and Google Gemini.
