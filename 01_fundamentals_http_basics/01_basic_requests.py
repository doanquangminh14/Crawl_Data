"""
Module 01: Nền tảng HTTP Request cơ bản
Nội dung:
1. Gửi GET Request với Query Parameters
2. Gửi POST Request với Form Data và JSON Payload
3. Kiểm tra Status Code và xử lý Exception an toàn
"""

import sys
import json
import requests

if sys.platform.startswith("win"):
    sys.stdout.reconfigure(encoding="utf-8")


def demo_get_request():
    """Demo gửi HTTP GET request kèm tham số truy vấn (query params)."""
    print("=" * 50)
    print("1. DEMO HTTP GET REQUEST")
    print("=" * 50)

    url = "https://httpbin.org/get"
    params = {
        "search": "laptop gaming",
        "page": 1,
        "sort": "price_asc"
    }

    try:
        # Gửi GET request kèm timeout để tránh bị treo vô hạn
        response = requests.get(url, params=params, timeout=10)
        
        # raise_for_status() sẽ ném ra HTTPError nếu mã phản hồi là 4xx hoặc 5xx
        response.raise_for_status()

        print(f"[+] Status Code: {response.status_code}")
        print(f"[+] Final URL: {response.url}")
        print(f"[+] Headers Content-Type: {response.headers.get('Content-Type')}")
        
        # Parse kết quả dạng JSON trả về từ server
        data = response.json()
        print("\n[+] Dữ liệu args nhận được từ Server:")
        print(json.dumps(data.get("args"), indent=2, ensure_ascii=False))

    except requests.exceptions.HTTPError as http_err:
        print(f"[-] Lỗi HTTP: {http_err}")
    except requests.exceptions.ConnectionError:
        print("[-] Không thể kết nối tới máy chủ (Lỗi mạng hoặc sai URL)!")
    except requests.exceptions.Timeout:
        print("[-] Request bị hết thời gian chờ (Timeout)!")
    except requests.exceptions.RequestException as err:
        print(f"[-] Đã xảy ra lỗi không xác định: {err}")


def demo_post_request():
    """Demo gửi HTTP POST request (Form Data vs JSON)."""
    print("\n" + "=" * 50)
    print("2. DEMO HTTP POST REQUEST")
    print("=" * 50)

    url = "https://httpbin.org/post"

    # Trường hợp 1: Gửi dạng JSON (Phổ biến với REST APIs hiện đại)
    json_payload = {
        "username": "minh_developer",
        "role": "admin",
        "tags": ["python", "scraping", "api"]
    }
    
    response_json = requests.post(url, json=json_payload, timeout=10)
    print(f"[+] POST JSON Status: {response_json.status_code}")
    print("[+] Server nhận payload JSON:")
    print(json.dumps(response_json.json().get("json"), indent=2, ensure_ascii=False))

    # Trường hợp 2: Gửi dạng Form-encoded (x-www-form-urlencoded - Thường gặp khi submit Form web cũ)
    form_data = {
        "login_id": "user123",
        "password": "super_secret_password"
    }
    response_form = requests.post(url, data=form_data, timeout=10)
    print(f"\n[+] POST Form Status: {response_form.status_code}")
    print("[+] Server nhận Form data:")
    print(json.dumps(response_form.json().get("form"), indent=2, ensure_ascii=False))


if __name__ == "__main__":
    demo_get_request()
    demo_post_request()
