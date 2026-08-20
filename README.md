
# SelfAid

SelfAid - Autonomous AI first-aid agent for humanitarian emergencies

# 🚑 SelfAid - Autonomous AI First-Aid Agent

[![Hackathon](https://img.shields.io/badge/Global%20AI%20Hackathon-Qwen%20Cloud-blue?style=for-the-badge)](https://devpost.com/software/selfaid-uwgoij)
[![Devpost](https://img.shields.io/badge/View%20on%20Devpost-Submit%20&%20Support-orange?style=for-the-badge&logo=devpost)](https://devpost.com/software/selfaid-uwgoij)

> **Save Lives. Not Data.**  
> A free, open-source humanitarian AI application that provides first-aid guidance even without internet.

## Description

SelfAid is a free, open-source humanitarian AI application that provides first aid guidance even without internet. It uses multi-modal input (voice, pictograms, photos) and works with Qwen Cloud AI.

## Features

- Multi-modal Input: Voice, pictograms, photos, touch interface
- Mountain Mode: Works offline with fall detection and SOS
- Zero Hallucination: RAG system based on WHO and Red Cross protocols
- Auto Emergency Calls: Automatic 112/911 calls with GPS
- Hybrid Architecture: Edge AI for offline functions + Cloud AI for advanced features

## Requirements

- Python 3.8 or higher
- Qwen Cloud API key (get free at: https://qwen.cloud)
- Internet connection (for cloud features)
- Smartphone with accelerometer (for Mountain Mode)

## Installation

Step 1: Clone the repository

git clone https://github.com/benmansorr1-sys/Selfaid.git
cd Selfaid
Step 2: Install dependencies

pip install -r requirements.txt

Step 3: Set up your Qwen API key
- Create a file named .env
- Add your API key: QWEN_API_KEY=your_api_key_here

## Testing Instructions

Run the main application:

python test_selfaid.py

Test specific features:

Test Voice Input:

python test_selfaid.py --test voice

Test Image Analysis:

python test_selfaid.py --test vision

Test Mountain Mode (Offline):

python test_selfaid.py --test mountain-mode

Test Emergency Call:

python test_selfaid.py --test emergency-call

Expected Output:
- Application should start without errors
- Voice input should be recognized
- Image analysis should return first-aid guidance
- Mountain Mode should detect falls and trigger SOS

## Usage

Step 1: Launch the app

python main.py

Step 2: Describe your pain
- Touch the body map, OR
- Use voice input, OR
- Upload a photo

Step 3: Receive guidance
- AI will provide step-by-step first aid instructions
- Based on WHO and Red Cross protocols

## Architecture

SelfAid uses a Hybrid Architecture:

- Edge AI (Offline): Fall detection, SOS activation, GPS storage
- Cloud AI (Online): Qwen-VL (vision), Qwen-Audio (voice), Qwen-Max (reasoning)
- RAG System: Retrieves from WHO, Red Cross, ICD-11 databases

See architecture_diagram.png for visual representation.

## Project Structure
Selfaid/
├── LICENSE
├── README.md
├── test_selfaid.py
├── main.py
├── src/
│ ├── voice_input.py
│ ├── vision_analysis.py
│ ├── mountain_mode.py
│ └── emergency_call.py
└── requirements.txt

## Technologies Used

- Qwen Cloud AI: Qwen-VL, Qwen-Audio, Qwen-Max
- RAG: WHO and Red Cross protocols
- Edge AI: Offline fall detection
- LoRa (optional): USB-C devices for long-range SOS

## Business Model

- B2C: 100% free for individuals (humanitarian mission)
- B2B: SelfAid Guardian for electric/autonomous vehicles (funds B2C)

## Team

Mansour Benaissa - Project Lead and Co-Inventor
- Top 33 finalist at WIPO Global Awards 2026
- 35+ years experience as professional plumber
- Co-inventor of mechanical automatic shower device

## Contributing

We welcome contributors! Looking for:
- Python/AI Developers (Qwen API, RAG)
- Mobile Developers (React Native/Flutter)
- Medical Advisors (volunteers)

## License

MIT License - See LICENSE file for details

## Contact

- GitHub: https://github.com/benmansorr1-sys/Selfaid
- Devpost: https://devpost.com/software/selfaid
- Discord: benmansorr1-sys

## Acknowledgments

- Qwen Cloud for AI models
- WHO and Red Cross for medical protocols
- Global AI Hackathon Series with Qwen Cloud

---

Save Lives. Not Data.


---

## 🛡️ Future Roadmap, Safety Protocols & Market Positioning

SelfAid is built with a deep understanding of real-world emergency constraints, medical ethics, and long-term sustainability. As we move beyond the hackathon phase, our development is guided by the following core principles:

### 1. Market Positioning & Offline Resilience
While advanced clinical AI systems (like Google's AMIE) excel in real-time video consultations for stable patients with reliable internet, **SelfAid is purpose-built for a different reality: emergency, offline, and low-resource scenarios.** 
- **Hardware Agnostic:** We are developing a "Quantized/Lightweight Edition" to ensure core features run smoothly on older or low-RAM devices, reserving heavy cloud processing (Qwen-VL/Max) only for when connectivity is available.
- **Fallback Communication:** While Mesh networks are a future goal, our immediate priority is a robust SMS fallback mechanism that triggers automatically upon detecting the faintest GSM signal, ensuring no SOS is ever lost.

### 2. Regulatory Clarity & Safety First
- **Not a Diagnostic Device:** SelfAid is strictly positioned as a **First-Aid Facilitator and Communication Bridge**. It does not replace professional medical diagnosis or human judgment.
- **Objective Triage Protocol:** Recognizing that pain perception is subjective and can be masked by shock, our system prioritizes objective red-flag symptoms (e.g., severe bleeding, breathing difficulty, unconsciousness) over the user's subjective pain description to trigger immediate emergency protocols.
- **Zero Hallucination:** All medical guidance is strictly anchored to validated WHO and Red Cross protocols via a RAG (Retrieval-Augmented Generation) system.

### 3. Sustainable Open-Source Model
To ensure the longevity of this humanitarian mission without relying on donations or compromising user privacy (no ads, no data selling):
- **B2C (Individuals):** 100% free, open-source (MIT License), with all sensitive medical data processed locally via Edge Computing.
- **B2B (SelfAid Guardian):** A commercial licensing model targeting automotive manufacturers (EVs/autonomous vehicles) and insurance fleets. Revenue from B2B directly funds the continuous development and server costs of the free B2C humanitarian application.

*SelfAid: Save Lives. Not Data.* 💙


