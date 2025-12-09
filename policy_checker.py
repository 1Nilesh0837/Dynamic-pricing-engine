"""policy_checker.py
Simple RAG policy checker using Pathway Document Store + LLM xPack or OpenAI fallback.
This module exposes `PolicyChecker.check_policy(sku, proposed_price, context)` which returns
{"allowed": bool, "violations": [...], "explanation": "..."}
"""
import os
from typing import Dict, Any
import requests
import json
from pathlib import Path

# Try to get API key from env
OPENAI_API_KEY = os.getenv('OPENAI_API_KEY')
POLICIES_DIR = Path('docs/policies')

class PolicyChecker:
    def __init__(self):
        # load local policy files into memory for basic retrieval
        self.policies = []
        if POLICIES_DIR.exists():
            for f in POLICIES_DIR.glob('*'):
                try:
                    self.policies.append({'id': f.name, 'text': f.read_text(encoding='utf-8')})
                except Exception as e:
                    print(f"Error reading policy {f}: {e}")

    def retrieve_relevant(self, sku: str, proposed_price: float, context: Dict[str, Any]):
        # naive retrieval: return all policies containing keywords. Replace with vector+BM25 retrieval.
        hits = []
        # simple keyword checking
        for p in self.policies:
            if any(word in p['text'].lower() for word in ['price', 'margin', 'map', 'advertis']):
                hits.append(p)
        return hits[:5]

    def call_llm(self, prompt: str) -> str:
        # fallback: use OpenAI completion (ensure OPENAI_API_KEY set)
        if not OPENAI_API_KEY:
            # simple heuristic fallback check if no key provided
            if 'min_margin' in prompt:
                # Naive failure simulation
                return json.dumps({'allowed': False, 'violations': ['min_margin_exceeded'], 'explanation': 'Proposed price below min margin (heuristic).'})
            return json.dumps({'allowed': True, 'violations': [], 'explanation': 'No violation detected (heuristic - no LLM key).'})

        headers = {"Authorization": f"Bearer {OPENAI_API_KEY}", "Content-Type": "application/json"}
        payload = {
            "model": "gpt-4o-mini",
            "messages": [
                {"role": "system", "content": "You are a compliance assistant. Output JSON: {allowed: bool, violations: list, suggested_price: number|null, explanation: string}"},
                {"role": "user", "content": prompt}
            ],
            "max_tokens": 300,
            "temperature": 0
        }
        try:
            resp = requests.post('https://api.openai.com/v1/chat/completions', headers=headers, json=payload, timeout=10)
            if resp.status_code == 200:
                data = resp.json()
                return data['choices'][0]['message']['content']
            else:
                print(f"OpenAI API Error: {resp.status_code} - {resp.text}")
                return json.dumps({'allowed': True, 'violations': [], 'explanation': 'LLM call failed (api error); default allow.'})
        except Exception as e:
            print(f"LLM Call Exception: {e}")
            return json.dumps({'allowed': True, 'violations': [], 'explanation': 'LLM call failed (exception); default allow.'})

    def check_policy(self, sku: str, proposed_price: float, context: Dict[str, Any]) -> Dict[str, Any]:
        passages = self.retrieve_relevant(sku, proposed_price, context)
        prompt = f"SKU: {sku}\nProposed price: {proposed_price}\nContext: {json.dumps(context)}\n\nPolicies:\n"
        for p in passages:
            prompt += f"--- {p['id']} ---\n{p['text']}\n\n"

        prompt += "\nReturn JSON with fields: allowed (bool), violations (list), suggested_price (number|null), explanation (string)."

        out = self.call_llm(prompt)
        try:
            # clean potential markdown fences
            out_clean = out.strip().replace('```json', '').replace('```', '')
            parsed = json.loads(out_clean)
        except Exception:
            # LLM returned text — attempt to extract JSON substring
            import re
            m = re.search(r"\{.*\}", out, re.S)
            if m:
                try:
                    parsed = json.loads(m.group(0))
                except:
                     parsed = {'allowed': True, 'violations': [], 'explanation': 'Could not parse LLM output (nested).'}
            else:
                parsed = {'allowed': True, 'violations': [], 'explanation': 'Could not parse LLM output (raw).'}

        # ensure keys exist
        parsed.setdefault('allowed', True)
        parsed.setdefault('violations', [])
        parsed.setdefault('explanation', '')
        parsed.setdefault('suggested_price', None)
        return parsed
