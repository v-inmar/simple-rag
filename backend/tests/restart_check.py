"""Host-side restart check for the isolated Compose library."""
import json
import subprocess
from urllib.request import Request, urlopen
from uuid import uuid4

origin = "http://127.0.0.1:18000"
compose = ["docker", "compose", "-p", "rag-basic-tests", "-f", "compose.yaml", "-f", "compose.test.yaml"]


def request(path, data=None, method=None, content="application/json"):
    req = Request(origin + "/api/" + path, data=data, method=method,
                  headers={"Origin":origin,"Content-Type":content})
    with urlopen(req, timeout=155) as response:
        return json.loads(response.read() or "null")


def upload(text):
    boundary = uuid4().hex
    data = (f'--{boundary}\r\nContent-Disposition: form-data; name="file"; filename="restart.txt"'
            f'\r\nContent-Type: text/plain\r\n\r\n{text}\r\n--{boundary}--\r\n')
    return request("documents",data.encode(),content="multipart/form-data; boundary="+boundary)["id"]


def restart():
    subprocess.run(compose + ["stop"],check=True)
    subprocess.run(compose + ["up","-d","--wait"],check=True)


def ids():
    return {item["id"] for item in request("documents")["documents"]}


if __name__ == "__main__":
    first = upload("The launch is in April")
    other = upload("Unrelated")
    restart()
    assert {first,other} <= ids()
    query = b'{"question":"What begins?"}'
    assert request("ask",query)["citations"][0]["document_id"] == first
    request("documents/"+first,method="DELETE")
    restart()
    assert first not in ids() and other in ids()
    assert not request("ask",query)["citations"]
    request("documents/"+other,method="DELETE")
    print("Restart and deletion persistence passed")
