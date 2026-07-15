## 🖥️ Interactive Content Moderation Dashboard

`SafeSpace AI` includes an interactive, multi-modal **Gradio** web application for real-time sandbox testing of text and visual moderation rules.

### Features
* **Multi-Modal Support:** Check raw user comments (Text Tab) or visual files (Image Tab).
* **Detailed Risk Metrics:** View granular breakdown categories including Hate Speech, Harassment, and Profanity.
* **Auto-Action Flags:** Decides whether content should be Auto-Published, Held for Manual Moderation, or Blocked outright.

### Launching the Dashboard Locally:
1. Move to the directory and activate your environment:
   ```bash
   cd SafeSpace-AI-Content-Moderation
   .\venv\Scripts\activate

  python safespace_ui.py

Access the web workspace: http://127.0.0.1:7862
