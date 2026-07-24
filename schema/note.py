def noteconvert(item):
    return {
        "id": str(item["_id"]),
        "title": item["title"],
        "content": item["content"],
        "important": item["important"]
    }

def noteconvertlist(items):
    return [noteconvert(item) for item in items]