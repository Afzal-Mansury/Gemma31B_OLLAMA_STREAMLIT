```
  ██████╗ ███████╗███╗   ███╗███╗   ███╗ █████╗ ██╗  ██╗
 ██╔════╝ ██╔════╝████╗ ████║████╗ ████║██╔══██╗██║  ██║
 ██║  ███╗█████╗  ██╔████╔██║██╔████╔██║███████║███████║
 ██║   ██║██╔══╝  ██║╚██╔╝██║██║╚██╔╝██║██╔══██║╚════██║
 ╚██████╔╝███████╗██║ ╚═╝ ██║██║ ╚═╝ ██║██║  ██║     ██║
  ╚═════╝ ╚══════╝╚═╝     ╚═╝╚═╝     ╚═╝╚═╝  ╚═╝     ╚═╝
                          
                    🚀 31B PARAMETER MODEL 🚀
                          RUN FREE ⚡
```

# Ollama Cloud Chat App

A Streamlit-based chat application that integrates with Ollama Cloud API to provide real-time conversations with large language models.

## Features

- 🤖 Interactive chat interface powered by Streamlit
- 🔄 Real-time streaming responses from Ollama Cloud API with **Gemma4:31B** model
- 🔑 Secure API key management via environment variables
- 📝 Support for custom model selection
- ⚡ Fast and responsive UI

## Model

This project uses **Gemma4:31B**, a high-performance 31 billion parameter language model providing excellent quality and reasoning capabilities.

## Project Structure

```
.
├── main.py              # Main Streamlit application
├── ollama.ipynb         # Jupyter notebook for exploration/testing
├── requirements.txt     # Python dependencies
├── README.md            # This file
└── .env                 # Environment variables (not tracked in git)
```

## Prerequisites

- Python 3.8 or higher
- Ollama Cloud API key
- Internet connection (for Ollama Cloud API)

## Installation

1. **Clone or navigate to the project directory:**
   ```bash
   cd path/to/1_Ollama
   ```

2. **Create and activate the virtual environment:**
   ```bash
   # Windows (PowerShell)
   .\.ollamaenv\Scripts\Activate.ps1
   
   # Windows (Command Prompt)
   .\ollamaenv\Scripts\activate.bat
   
   # macOS/Linux
   source ./ollamaenv/bin/activate
   ```

3. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

## Configuration

1. **Create a `.env` file in the project root:**
   ```bash
   touch .env  # macOS/Linux
   # or manually create .env on Windows
   ```

2. **Add your Ollama Cloud credentials to `.env`:**
   ```
   OLLAMA_API_KEY=your_api_key_here
   OLLAMA_MODEL=model_name_here
   ```

   Example:
   ```
   OLLAMA_API_KEY=sk-xxx-xxxxxx
   OLLAMA_MODEL=gemma4:31b
   ```

## Usage

### Run the Streamlit App

```bash
streamlit run main.py
```

The app will open in your default browser at `http://localhost:8501`

### Using the Chat Interface

1. Enter your prompt in the text area
2. Click "Generate Response"
3. View the model's response in real-time as it streams

### Using the Jupyter Notebook

```bash
jupyter notebook ollama.ipynb
```

## Dependencies

- **streamlit** - Web framework for the chat interface
- **ollama** - Ollama API client
- **python-dotenv** - Environment variable management
- **openai** - OpenAI library (optional compatibility)
- **ipykernel** - Jupyter kernel support

See `requirements.txt` for detailed version information.

## File Descriptions

| File | Description |
|------|-------------|
| `main.py` | Main Streamlit application with chat UI and API integration |
| `ollama.ipynb` | Jupyter notebook for testing and experimentation |
| `requirements.txt` | Project dependencies |
| `.env` | Environment variables (API keys, model name) - not committed to git |

## Troubleshooting

### `OLLAMA_API_KEY not found in .env`
- Ensure `.env` file exists in the project root
- Verify the `OLLAMA_API_KEY` is correctly set
- Reload the Streamlit app after adding/updating `.env`

### Connection Error to Ollama Cloud
- Check your internet connection
- Verify API key is valid and active
- Ensure the Ollama service is operational

### Response Streaming Issues
- Check that `streaming=True` is enabled in the API call
- Verify model name is correct and available

## API Reference

The app uses the Ollama Client to interact with Ollama Cloud API:

```python
client.chat(
    model=MODEL_NAME,
    messages=[{"role": "user", "content": user_prompt}],
    stream=True  # Enable streaming for real-time responses
)
```

## Development Notes

- This is a learning resource project from the GenAI API course
- Model selection is configurable via environment variables
- The app uses streaming for better UX with real-time response display

## License

This is a learning resource. Use freely for educational purposes.

## References

- [Streamlit Documentation](https://docs.streamlit.io/)
- [Ollama Cloud API](https://ollama.com/)
- [Python Environment Variables](https://docs.python.org/3/library/os.html#os.getenv)
