import os
from dotenv import load_dotenv

load_dotenv()

# Chatbot Configuration
CHATBOT_URL = os.getenv("CHATBOT_URL", "http://localhost:8000")
API_BASE_URL = os.getenv("API_BASE_URL", "http://localhost:8000/api")

# Test Configuration
DEFAULT_TIMEOUT = 10
MAX_RESPONSE_TIME = 2.0  # seconds
CONCURRENT_LOAD = 80

# LLM Configuration
OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")
HUGGINGFACE_API_KEY = os.getenv("HUGGINGFACE_API_KEY")

# Test Data Paths
TEST_PROMPTS_PATH = "fixtures/test_prompts.json"
EXPECTED_RESPONSES_PATH = "fixtures/expected_responses.json"