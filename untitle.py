# 1. Create a project directory and navigate into it
mkdir data-science-lab && cd data-science-lab

# 2. Create and activate a virtual environment
python -m venv venv
# Windows (Command Prompt / PowerShell):
venv\Scripts\activate
# macOS / Linux:
source venv/bin/activate

# 3. Install JupyterLab and essential libraries
pip install jupyterlab pandas numpy matplotlib seaborn scikit-learn

# 4. Launch JupyterLab
jupyter lab