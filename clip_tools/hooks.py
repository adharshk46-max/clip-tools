"""A tiny, transparent hook heuristic.

This is a checklist score, not a virality predictor: short hooks with
a question or a number tend to be clearer on screen. Use it to catch
hooks that are too long to read in the first two seconds.
"""
def hook_score(hook):
    words=hook.split()
    score=0; reasons=[]
    if 1<=len(words)<=7: score+=2; reasons.append("short enough to read in 2s")
    elif len(words)>10: reasons.append("over 10 words: hard to read fast")
    if "?" in hook: score+=1; reasons.append("question opens a loop")
    if any(ch.isdigit() for ch in hook): score+=1; reasons.append("number adds specificity")
    if hook.strip().endswith("!"): score+=1; reasons.append("energy marker")
    return {"score":score,"max":5,"words":len(words),"reasons":reasons}
