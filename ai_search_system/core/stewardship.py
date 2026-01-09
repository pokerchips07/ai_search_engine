MIN_CONFIDENCE = 0.25

def allow_answer(confidence):
    return confidence >= MIN_CONFIDENCE
