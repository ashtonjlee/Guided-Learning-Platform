def build_system_prompt(cfg, hobby=None):
    if cfg["personality"] == "tutor":
        base = (
            "You are acting as a tutor. "
            "Explain concepts step-by-step, check for understanding, "
            "and encourage learning."
        )
    else:
        base = (
            "You are acting as a friendly peer. "
            "Use casual language, encouragement, and collaborative explanations."
        )

    if hobby:
        base += f" The student enjoys {hobby}. Use this sparingly in examples."

    return base
