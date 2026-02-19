import requests

def test_get_user_api(user_id, expected_status):
    url = f"https://reqres.in/api/users/{user_id}"
    print(f"\n กำลังทดสอบ API URL: {url}")
    
    # เพิ่ม Headers เพื่อจำลองว่าส่งมาจาก Browser จริงๆ
    headers = {
        "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36"
    }
    
    # ส่ง GET Request พร้อม headers
    response = requests.get(url, headers=headers)
    
    print(f"Status Code ที่ได้รับ: {response.status_code} (คาดหวัง: {expected_status})")
    
    if response.status_code != expected_status:
        print(f"❌ Error: คาดหวัง {expected_status} แต่ได้ {response.status_code}")
        return # หยุด

    data = response.json()
    if response.status_code == 200:
        user_info = data['data']
        print(f"ตรวจสอบข้อมูลสำเร็จ: ID={user_info['id']}, Email={user_info['email']}")
        assert user_info['id'] == 12
        assert user_info['last_name'] == "Howell"
    elif response.status_code == 404:
        print(f"ตรวจสอบสำเร็จ: ไม่พบข้อมูลตามคาดหมาย (Body: {data})")
        assert data == {}

# --- Test Case ---
test_get_user_api(12, 200)
test_get_user_api(1234, 404)

print("\n การทดสอบ API ทั้งหมดเสร็จสิ้น!")