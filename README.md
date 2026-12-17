# 🛡️ ANiMExANiME Cyber Log Analyzer

**ANiMExANiME Universe TECH** — original defensive security tool. Analyze logs **you own** to spot brute-force attempts, top IPs, and HTTP errors. No attacking, no scanning others — defense only.

## ✨ Features
- Failed-login detection with per-IP counts + alerts at 5+ failures
- Top IP addresses and HTTP 4xx/5xx summary
- Built-in demo with safe example IPs (203.0.113.x is documentation range)
- Pure Python standard library

## ▶️ Run it
```bash
git clone https://github.com/AnimexAnime/animex-cyber-log-analyzer.git
cd animex-cyber-log-analyzer
python3 log_analyzer.py --demo
python3 log_analyzer.py /var/log/auth.log
python3 log_analyzer.py access.log
```
Next steps after an alert: enable MFA, use strong unique passwords / SSH keys, keep software updated, consider fail2ban or your host's firewall, and review accounts. Only analyze systems you own or are authorized to defend.

## 🤖 Legit AI/agent help for defense
Use local AI (Ollama https://ollama.com) or official APIs with your own key in an env var to explain log patterns — never paste secrets, tokens, or private user data into cloud AI. Full guide: [AI Agent Bot Toolkit](https://github.com/AnimexAnime/animex-ai-agent-bot-toolkit).

## 🌌 ANiMExANiME Universe TECH — More Projects
**New:** [AI Agent Bot Toolkit](https://github.com/AnimexAnime/animex-ai-agent-bot-toolkit) · [AI Text Summarizer](https://github.com/AnimexAnime/animex-ai-text-summarizer) · [AI Prompt Lab](https://github.com/AnimexAnime/animex-ai-prompt-lab) · [Cyber Log Analyzer](https://github.com/AnimexAnime/animex-cyber-log-analyzer) · [Focus Quest Timer](https://github.com/AnimexAnime/animex-focus-quest-timer) · [API Health Checker](https://github.com/AnimexAnime/animex-api-health-checker)

**Classics:** [AI Chatbot](https://github.com/AnimexAnime/animex-ai-chatbot) · [AI Recommender](https://github.com/AnimexAnime/animex-ai-recommender) · [AI Sentiment](https://github.com/AnimexAnime/animex-ai-sentiment) · [Pixel Quest](https://github.com/AnimexAnime/animex-pixel-quest) · [Task Quest](https://github.com/AnimexAnime/animex-task-quest) · [Safe File Organizer](https://github.com/AnimexAnime/animex-safe-file-organizer) · [Password Strength](https://github.com/AnimexAnime/animex-password-strength)

## 🔗 Connect
- GitHub: https://github.com/AnimexAnime
- About.me: https://about.me/elaminehamlil
- LinkedIn: https://www.linkedin.com/in/anime-anime-291a95396

## 📄 License
MIT — see [LICENSE](LICENSE). Original project by ANiMExANiME Universe TECH.
