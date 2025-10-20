
# Create a virtual environment
python3 -m venv venv

# Activate the virtual environment
source venv/bin/activate

# Deactivate the virtual environment
deactivate  

# Install packages
pip install requests

# Save installed packages to requirements.txt
pip freeze > requirements.txt

# Install packages from requirements.txt
pip install -r requirements.txt

# Install OpenAI package (for chat completions)
pip install openai
