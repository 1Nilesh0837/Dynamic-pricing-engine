# 🎤 Hackathon Pitch & Demo Script: Dynamic Pricing Engine

**Project Name:** Dynamic Pricing Engine (Cyberpunk Edition)
**Tagline:** "Profitability meets Compliance — in Real-Time."

---

## ⚡ The Hook (30 Seconds)
"Pricing is broken. Companies either leave money on the table with static prices or get sued for compliance violations with black-box AI.

What if you could have the best of both worlds?
We built the **Dynamic Pricing Engine**. It’s a **Real-Time, Hybrid AI system** that optimizes prices instantly while using a **Local RAG Agent** to enforce compliance rules. It’s fast, it’s safe, and it runs completely offline."

---

## 🚀 The Demo Walkthrough (2 Minutes)

### Step 1: The Visual (Show Dashboard)
*Action: Open the Dashboard (Overview Page).*
"This is our mission control. What you're seeing is **streaming data**.
-   Every raw signal hits our **Pathway Pipeline**.
-   We process features, calculate margins, and predict prices in milliseconds.
-   Notice the **Cyberpunk UI** — this isn't just a spreadsheet; it's a live decision center."

### Step 2: The Agent (Show AI Agent Page)
*Action: Navigate to 'AI Agent'.*
"Now, here’s the magic. We don't just blindly trust the model. We have a **Rule-Based RAG Agent** guarding the system.
Let's try to set a price that violates policy."

*Action: Type in chat: 'Can I set the price of SKU-001 to $5?' (Assuming cost is higher).*
"I ask the local AI checking our policy docs... and boom. It blocks it.
It cites the specific **Anti-Dumping Policy** from our local markdown files. No API calls to OpenAI. 100% private."

### Step 3: The Tech (Brief Explain)
"Under the hood:
1.  **Pathway**: For the streaming data backbone.
2.  **Ollama + Llama 3.2**: For local reasoning.
3.  **Streamlit**: For this beautiful frontend.
It's a complete, enterprise-grade pricing loop running on a laptop."

---

## 🏁 The Closing
"Dynamic Pricing doesn't have to be dangerous. With our engine, businesses stay profitable *and* compliant. usage-based, privacy-first, and real-time. Thank you."

---

## 🛠️ Q&A Cheat Sheet
-   **Q: How fast is it?**
    -   A: The Pathway engine processes each event in micro-batches. The latency is sub-second.
-   **Q: What LLM do you use?**
    -   A: We use a local Llama 3.2 via Ollama for zero-cost, private inference.
-   **Q: Can it scale?**
    -   A: Yes, Pathway is built for Rust-based speed and can handle high-throughput streams (Kafka, Redpanda).
