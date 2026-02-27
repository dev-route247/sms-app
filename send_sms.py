import http.client
import json

conn = http.client.HTTPSConnection("api.infobip.com")
payload = json.dumps({
    "messages": [
        {
            "destinations": [{"to":"2348030492545"}],
            "from": "447491163443",
            "text": "Hello, this SMS came from Python application.\nThank you."
        }
    ]
})
headers = {
    'Authorization': 'App 00644c84750a2a5fb0de89830c58d12c-cdfe880c-ed21-4763-bb51-7035b5e85111',
    'Content-Type': 'application/json',
    'Accept': 'application/json'
}
conn.request("POST", "/sms/2/text/advanced", payload, headers)
res = conn.getresponse()
data = res.read()
print("SMS sent\n\n"+data.decode("utf-8"))