import os
from openai import OpenAI

STYLE_GUIDES = {
    "克鲁苏神话": """- **风格指示:** 故事应充满宇宙恐怖和不可名状的氛围。将“核心担忧”比作凡人无法理解的、来自深渊的低语或阴影。将“灵感”描绘成一种在疯狂边缘闪耀的、微弱但坚定的理智之光。重点在于渺小个体面对无尽未知时的勇气。""",
    "中国神话": """- **风格指示:** 故事应充满古典东方的韵味。将“核心担忧”比作修行路上的“心魔”或“天劫”。将“灵感”描绘成一次顿悟、一件法宝、或一种传承自上古神明的力量。重点在于通过考验、逆天改命的坚韧。""",
    "幽默风格": """- **风格指示:** 故事应轻松、诙谐、甚至带点自嘲。将“核心担忧”描绘成一件荒诞又好笑的囧事。将“灵感”作为一个意想不到的、脑洞大开的破局方式。用一种“好吧，这事虽然很尬，但我还是搞定了”的乐观态度来结尾。""",
    "网络热梗": """- **风格指示:** 故事应接地气，像一个资深网民在“玩梗”。巧妙地、不生硬地将1-2个当前流行的网络热梗融入叙事中，用以解构“核心担忧”。例如，将困境称为“水逆”，将灵感称为“觉醒了XX血脉”。语言风格要风趣、易懂。"""
}

def get_story(situation, thought, emotion, inspiration, length="long"):
    try:
        client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"), base_url="https://api.deepseek.com")

        style_guide = STYLE_GUIDES.get(inspiration, """- **风格指示:** 将用户的“核心担忧”进行比喻化处理，并将用户的“灵感来源”作为克服困境的关键力量或智慧。故事应积极向上，充满力量。""")
        
        if length == "short":
            prompt = f"""
            **# 角色:** 你是一位善于一针见血的智者。
            **# 任务:** 根据用户提供的“情景”、“念头”和“感受”，并结合“灵感”，洞察核心问题，并给出一句强有力的、充满启发性的一句话总结。
            **# 规则:**
            1. 必须是【一句话】，字数不超过40个字。
            2. 语言风格要【简洁易懂】、【直击人心】。
            3. 直接输出这句话，不要有任何多余的解释。
            {style_guide}
            **# 用户输入:**
            - 情景: {situation}
            - 念头: {thought}
            - 感受: {emotion}
            - 灵感: {inspiration}
            请输出你的一句话总结：
            """
        else: # length == "long"
            prompt = f"""
            **# 角色 (Role):** 你是一位顶级的叙事治疗师和富有想象力的作家，拥有基于认知行为疗法（CBT）的深刻洞察力。
            **# 任务 (Task):** 根据用户提供的CBT三元组（情景-自动化思维-核心情绪），结合他选择的灵感来源，创作一个200-300字的短篇英雄故事，帮助用户获得认知重构和情感赋能。
            **# 创作规则 (Constraints):**
            1.  **叙事视角:** 必须使用第二人称“你”。
            2.  **故事结构 (严格遵循):**
                - **开篇(情景):** 从用户描述的“客观情景”切入。
                - **发展(思维与情绪):** 将“自动化思维”和“核心情绪”人格化或比喻化为核心冲突。
                - **转折(灵感):** 将“灵感来源”作为关键转折点。
                - **结局(赋能):** 描述“你”如何运用灵感战胜冲突，并以希望结尾。
            3.  **语言风格:** 温暖、有力、**清晰易懂**，充满想象力，避免空洞说教和**晦涩的词汇**。
            {style_guide}
            **# 用户提供的CBT原料 (Context):**
            - **客观情景:** {situation}
            - **我的自动化思维:** {thought}
            - **我的核心情绪:** {emotion}
            - **灵感来源:** {inspiration}
            请开始你的创作。
            """
        
        messages = [{"role": "user", "content": prompt}]
        response = client.chat.completions.create(model="deepseek-chat", messages=messages)
        story = response.choices[0].message.content
        return story

    except Exception as e:
        print(f"DeepSeek Provider Error: {e}")
        return None