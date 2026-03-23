import os
from dotenv import load_dotenv
load_dotenv()


print("Testing Databricks...")
try:
    from databricks import sql
    conn = sql.connect(
        server_hostname=os.getenv("DATABRICKS_SERVER_HOSTNAME"),
        http_path=os.getenv("DATABRICKS_HTTP_PATH"),
        access_token=os.getenv("DATABRICKS_TOKEN"),
    )
    cursor = conn.cursor()
    cursor.execute("SELECT 1 AS test")
    row = cursor.fetchone()
    print(f"  SUCCESS: {row}")
    conn.close()
except Exception as e:
    print(f"  FAILED: {e}")


print("Testing Slack...")
try:
    from slack_sdk import WebClient
    client = WebClient(token=os.getenv("SLACK_BOT_TOKEN"))
    resp = client.auth_test()
    print(f"  SUCCESS: bot={resp['bot_id']}, user={resp['user']}")
except Exception as e:
    print(f"  FAILED: {e}")


print("Testing ChromaDB...")
try:
    import chromadb
    client = chromadb.Client()
    col = client.create_collection("testconn")
    col.add(documents=["hello"], ids=["1"])
    client.delete_collection("testconn")
    print("  SUCCESS")
except Exception as e:
    print(f"  FAILED: {e}")


print("Testing Ollama...")
try:
    import httpx, json
    r = httpx.post(
        "http://127.0.0.1:11434/api/generate",
        json={"model":"mannix/defog-llama3-sqlcoder-8b",
              "prompt":"Say hello","stream":False,
              "options":{"num_predict":5}},
        timeout=30
    )
    text = r.json()["response"].strip()
    print(f"  SUCCESS: '{text[:40]}'")
except Exception as e:
    print(f"  FAILED: {e}")
print("Testing Cerebras...")
try:
    from cerebras.cloud.sdk import Cerebras as _Cerebras
    _cb = _Cerebras(api_key=os.getenv("CEREBRAS_API_KEY"))
    r = _cb.chat.completions.create(
        model="qwen-3-235b-a22b-instruct-2507",
        messages=[{"role":"user","content":"Say OK"}],
        max_tokens=5
    )
    text = r.choices[0].message.content.strip()
    print(f"  SUCCESS: '{text}'")
except Exception as e:
    print(f"  FAILED: {e}")
