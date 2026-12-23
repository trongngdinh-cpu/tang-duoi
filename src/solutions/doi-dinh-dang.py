import json

def khoi(vai, b):
    match b:
        case {"type": "text", "text": t}:
            return {"role": vai, "content": t}
        case {"type": "tool_use", "id": i, "name": n, "input": x}:
            return {"type": "function_call", "call_id": i, "name": n, "arguments": json.dumps(x, ensure_ascii=False)}
        case {"type": "tool_result", "tool_use_id": i, "content": c}:
            return {"type": "function_call_output", "call_id": i, "output": c}
    raise ValueError(f"không đổi được khối {b.get('type')}")

def doi(body):
    ra = {"model": body["model"], "max_output_tokens": body["max_tokens"]}
    if body.get("system"):
        ra["instructions"] = body["system"]
    ra["input"] = []
    for t in body["messages"]:
        c = t["content"]
        ra["input"] += [{"role": t["role"], "content": c}] if isinstance(c, str) else [khoi(t["role"], b) for b in c]
    if body.get("tools"):
        ra["tools"] = [{"type": "function", "name": t["name"], "description": t["description"], "parameters": t["input_schema"]} for t in body["tools"]]
    return ra
