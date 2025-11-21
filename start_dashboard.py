#!/usr/bin/env python
import os
import subprocess
import sys

# Create .streamlit directory and credentials file
streamlit_dir = os.path.expanduser("~/.streamlit")
os.makedirs(streamlit_dir, exist_ok=True)

credentials_file = os.path.join(streamlit_dir, "credentials.toml")
with open(credentials_file, "w") as f:
    f.write('[general]\nemail = ""\n')

# Now run streamlit
os.chdir(r"g:\Midterm")
subprocess.run([sys.executable, "-m", "streamlit", "run", r".\Visualization\dashboard.py"])
