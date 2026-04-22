import re
import openai
from core.config import load_config

def extract_by_regex(text):
    config = load_config()
    priority = config.get("priority", ["url", "email", "phone", "qq"])
    
    # Store compiled patterns
    pattern_dict = {
        "url": r'https?://[^\s]+',
        "email": r'[a-zA-Z0-9_.+-]+@[a-zA-Z0-9-]+\.[a-zA-Z0-9-.]+',
        "phone": r'1[3-9]\d{9}',
        "qq": r'[1-9][0-9]{4,10}'
    }
    
    for p_type in priority:
        if p_type in pattern_dict:
            match = re.search(pattern_dict[p_type], text)
            if match:
                return match.group(0)
    return None

def extract_by_llm(text):
    config = load_config()
    api_key = config.get("llm_api_key", "").strip()
    if not api_key:
        return None
        
    priority_list = config.get("priority", ["url", "email", "phone", "qq"])
    priority_str = " > ".join(priority_list)
    
    system_prompt = (
        "You are a smart clipboard assistant. Extract the single most important piece of information from the following text based on priority. "
        f"If the text contains multiple actionable types, STRICTLY follow this priority map (Highest to lowest): {priority_str}. "
        "Respond ONLY with the exact extracted string, and absolutely nothing else. If nothing seems useful, return an empty string."
    )
    
    try:
        client = openai.OpenAI(
            api_key=api_key,
            base_url=config.get("llm_base_url", "https://api.openai.com/v1").strip()
        )
        
        response = client.chat.completions.create(
            model=config.get("llm_model", "gpt-3.5-turbo").strip(),
            messages=[
                {"role": "system", "content": system_prompt},
                {"role": "user", "content": text}
            ],
            max_tokens=256,
            temperature=0
        )
        
        content = response.choices[0].message.content.strip()
        return content if content else None
    except Exception as e:
        print(f"[LLM Error]: {e}")
        return None

def do_extract(text):
    if not text or not text.strip():
        return text
    
    # 1. Fast Regex Match
    res = extract_by_regex(text)
    if res:
        return res
    
    # 2. Intelligent LLM Extraction Match
    res = extract_by_llm(text)
    if res:
        return res
        
    return text
