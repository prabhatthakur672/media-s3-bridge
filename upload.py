import requests

url_data = {
    # presignedPost from API response
    "url": "https://evento-media.s3.amazonaws.com/",
        "fields": {
            "Content-Type": "audio/mpeg",
            "key": "uploads/demo.mp3",
            "x-amz-algorithm": "AWS4-HMAC-SHA256",
            "x-amz-credential": "AKIAU72LGQZUIIEAGLGX/20250907/ap-south-1/s3/aws4_request",
            "x-amz-date": "20250907T084452Z",
            "policy": "eyJleHBpcmF0aW9uIjogIjIwMjUtMDktMDdUMDg6NDk6NTJaIiwgImNvbmRpdGlvbnMiOiBbeyJDb250ZW50LVR5cGUiOiAiYXVkaW8vbXBlZyJ9LCB7ImJ1Y2tldCI6ICJldmVudG8tbWVkaWEifSwgeyJrZXkiOiAidXBsb2Fkcy9kZW1vLm1wMyJ9LCB7IngtYW16LWFsZ29yaXRobSI6ICJBV1M0LUhNQUMtU0hBMjU2In0sIHsieC1hbXotY3JlZGVudGlhbCI6ICJBS0lBVTcyTEdRWlVJSUVBR0xHWC8yMDI1MDkwNy9hcC1zb3V0aC0xL3MzL2F3czRfcmVxdWVzdCJ9LCB7IngtYW16LWRhdGUiOiAiMjAyNTA5MDdUMDg0NDUyWiJ9XX0=",
            "x-amz-signature": "81c8fca43c242627a13f32ca00a5f9028227818e6f973ab9159f5872737ea123"
        }
}



file_name = url_data["fields"]["key"].split("/")[-1]
print("FIle name----------------:", file_name)


file_path = "test_media/demo.mp3"
with open(file_path, "rb") as f:
    files = {"file": (file_name, f)}
    response = requests.post(url_data["url"], data=url_data["fields"], files=files)

print("Upload status:", response.status_code)
