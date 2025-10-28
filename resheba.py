import requests

def handler(request):
    url = request.args.get("url")
    if not url or not url.startswith("https://resheba.top"):
        return {"status": 400, "body": "Invalid URL"}

    try:
        r = requests.get(url)
        return {
            "status": r.status_code,
            "headers": {"Content-Type": r.headers.get("Content-Type")},
            "body": r.content
        }
    except Exception as e:
        return {"status": 500, "body": str(e)}
