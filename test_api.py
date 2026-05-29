#!/usr/bin/env python3
"""
Simple API test script for SysML v2 Sandbox
"""
import requests
import json

BASE_URL = "http://localhost:8000"

def test_health():
    """Test health endpoint"""
    print("Testing /health...")
    response = requests.get(f"{BASE_URL}/health")
    print(f"Status: {response.status_code}")
    print(json.dumps(response.json(), indent=2))
    print()

def test_list_files():
    """Test file listing"""
    print("Testing /files/list...")
    response = requests.get(f"{BASE_URL}/files/list")
    print(f"Status: {response.status_code}")
    data = response.json()
    print(f"Found {len(data['files'])} files")
    for f in data['files'][:5]:
        print(f"  - {f['name']} ({'dir' if f['is_directory'] else 'file'})")
    print()

def test_read_file():
    """Test reading a file"""
    print("Testing /files/read...")
    response = requests.post(
        f"{BASE_URL}/files/read",
        json={"path": "hello.sysml"}
    )
    print(f"Status: {response.status_code}")
    if response.status_code == 200:
        data = response.json()
        print(f"File size: {data['size']} bytes")
        print(f"First 100 chars: {data['content'][:100]}...")
    print()

def test_parse():
    """Test parsing SysML"""
    print("Testing /translate/parse...")
    sysml_content = """
package TestPackage {
    part def Vehicle {
        attribute mass;
    }
    requirement TestReq {
        doc /* Test requirement */
    }
}
"""
    response = requests.post(
        f"{BASE_URL}/translate/parse",
        json={"content": sysml_content}
    )
    print(f"Status: {response.status_code}")
    if response.status_code == 200:
        data = response.json()
        print(f"Success: {data['success']}")
        print(f"Elements: {len(data['elements'])}")
        print(f"Diagnostics: {len(data['diagnostics'])}")
        for elem in data['elements']:
            print(f"  - {elem['type']}: {elem['name']}")
    print()

def test_examples():
    """Test examples endpoint"""
    print("Testing /examples/available...")
    response = requests.get(f"{BASE_URL}/examples/available")
    print(f"Status: {response.status_code}")
    print(json.dumps(response.json(), indent=2))
    print()

if __name__ == "__main__":
    print("SysML v2 Sandbox API Tests")
    print("=" * 50)
    print()

    try:
        test_health()
        test_list_files()
        test_read_file()
        test_parse()
        test_examples()
        print("✓ All tests completed!")
    except requests.exceptions.ConnectionError:
        print("✗ Error: Cannot connect to API server.")
        print("  Make sure the server is running:")
        print("  cd apps/server && ./start_backend.sh")
    except Exception as e:
        print(f"✗ Error: {e}")
