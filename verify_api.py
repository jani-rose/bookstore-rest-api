import requests

BASE_URL = 'http://127.0.0.1:8000/api/'

def run_tests():
    print("\n[START] Starting Book Store REST API Verification Tests...\n")
    
    # ----------------------------------------------------
    # Test 1: Accessing Book APIs without Authentication
    # ----------------------------------------------------
    print("Test 1: Accessing Book APIs without Authentication")
    res = requests.get(BASE_URL + 'books/')
    if res.status_code == 401:
        print("[SUCCESS] Success: Blocked unauthorized request (401 Unauthorized)")
    else:
        print(f"[FAIL] Failed: Got status code {res.status_code}, expected 401")
        return False

    # ----------------------------------------------------
    # Test 2: User Registration
    # ----------------------------------------------------
    print("\nTest 2: User Registration (testuser1 & testuser2)")
    # Test 2a: Register testuser1
    user1_data = {
        "username": "testuser1",
        "email": "testuser1@example.com",
        "password": "password123"
    }
    res = requests.post(BASE_URL + 'register/', json=user1_data)
    if res.status_code == 201:
        print("[SUCCESS] Success: Registered testuser1 successfully (201 Created)")
    else:
        print(f"[FAIL] Failed to register testuser1: {res.status_code} - {res.text}")
        return False

    # Test 2b: Prevent duplicate username
    res = requests.post(BASE_URL + 'register/', json=user1_data)
    if res.status_code == 400:
        print("[SUCCESS] Success: Blocked duplicate username registration (400 Bad Request)")
    else:
        print(f"[FAIL] Failed: Allowed duplicate username. Status {res.status_code}")
        return False

    # Test 2c: Prevent duplicate email
    user2_bad_email = {
        "username": "testuser2",
        "email": "testuser1@example.com",
        "password": "password123"
    }
    res = requests.post(BASE_URL + 'register/', json=user2_bad_email)
    if res.status_code == 400:
        print("[SUCCESS] Success: Blocked duplicate email registration (400 Bad Request)")
    else:
        print(f"[FAIL] Failed: Allowed duplicate email. Status {res.status_code}")
        return False

    # Test 2d: Register testuser2
    user2_data = {
        "username": "testuser2",
        "email": "testuser2@example.com",
        "password": "password123"
    }
    res = requests.post(BASE_URL + 'register/', json=user2_data)
    if res.status_code == 201:
        print("[SUCCESS] Success: Registered testuser2 successfully (201 Created)")
    else:
        print(f"[FAIL] Failed to register testuser2: {res.status_code} - {res.text}")
        return False

    # ----------------------------------------------------
    # Test 3: User Login (JWT Token Generation)
    # ----------------------------------------------------
    print("\nTest 3: User Login (JWT Token)")
    login_data1 = {
        "username": "testuser1",
        "password": "password123"
    }
    res1 = requests.post(BASE_URL + 'login/', json=login_data1)
    if res1.status_code == 200:
        tokens1 = res1.json()
        access_token1 = tokens1.get('access')
        refresh_token1 = tokens1.get('refresh')
        if access_token1 and refresh_token1:
            print("[SUCCESS] Success: Logged in testuser1. Received Access & Refresh tokens.")
        else:
            print("[FAIL] Failed: Response missing tokens")
            return False
    else:
        print(f"[FAIL] Failed login for testuser1: {res1.status_code} - {res1.text}")
        return False

    login_data2 = {
        "username": "testuser2",
        "password": "password123"
    }
    res2 = requests.post(BASE_URL + 'login/', json=login_data2)
    if res2.status_code == 200:
        tokens2 = res2.json()
        access_token2 = tokens2.get('access')
        refresh_token2 = tokens2.get('refresh')
        print("[SUCCESS] Success: Logged in testuser2.")
    else:
        print(f"[FAIL] Failed login for testuser2: {res2.status_code} - {res2.text}")
        return False

    headers1 = {"Authorization": f"Bearer {access_token1}"}
    headers2 = {"Authorization": f"Bearer {access_token2}"}

    # ----------------------------------------------------
    # Test 4: Add Books
    # ----------------------------------------------------
    print("\nTest 4: Add Books")
    # Add Book 1 for user1
    book1_data = {
        "title": "Django for Beginners",
        "author": "William S. Vincent",
        "description": "A complete guide to build web apps with Django",
        "price": "39.99"
    }
    res = requests.post(BASE_URL + 'books/', json=book1_data, headers=headers1)
    if res.status_code == 201:
        book1_id = res.json().get('id')
        print(f"[SUCCESS] Success: Added book 1 for testuser1 (ID: {book1_id})")
    else:
        print(f"[FAIL] Failed to add book for testuser1: {res.status_code} - {res.text}")
        return False

    # Add Book 2 for user1
    book2_data = {
        "title": "Python Programming",
        "author": "John Zelle",
        "description": "Introduction to computer science using Python",
        "price": "29.50"
    }
    res = requests.post(BASE_URL + 'books/', json=book2_data, headers=headers1)
    if res.status_code == 201:
        book2_id = res.json().get('id')
        print(f"[SUCCESS] Success: Added book 2 for testuser1 (ID: {book2_id})")
    else:
        print(f"[FAIL] Failed to add book 2 for testuser1: {res.status_code} - {res.text}")
        return False

    # Add Book 3 for user2
    book3_data = {
        "title": "Advanced Python Guide",
        "author": "Fluent Python author",
        "description": "Deep dive into python features",
        "price": "49.99"
    }
    res = requests.post(BASE_URL + 'books/', json=book3_data, headers=headers2)
    if res.status_code == 201:
        book3_id = res.json().get('id')
        print(f"[SUCCESS] Success: Added book for testuser2 (ID: {book3_id})")
    else:
        print(f"[FAIL] Failed to add book for testuser2: {res.status_code} - {res.text}")
        return False

    # ----------------------------------------------------
    # Test 5: List Books
    # ----------------------------------------------------
    print("\nTest 5: List Books (Should return only user's own books)")
    res = requests.get(BASE_URL + 'books/', headers=headers1)
    if res.status_code == 200:
        books = res.json()
        if len(books) == 2:
            print("[SUCCESS] Success: testuser1 retrieved exactly their 2 books.")
        else:
            print(f"[FAIL] Failed: testuser1 retrieved {len(books)} books, expected 2.")
            return False
    else:
        print(f"[FAIL] Failed listing books: {res.status_code}")
        return False

    res = requests.get(BASE_URL + 'books/', headers=headers2)
    if res.status_code == 200:
        books = res.json()
        if len(books) == 1:
            print("[SUCCESS] Success: testuser2 retrieved exactly their 1 book.")
        else:
            print(f"[FAIL] Failed: testuser2 retrieved {len(books)} books, expected 1.")
            return False
    else:
        print(f"[FAIL] Failed listing books: {res.status_code}")
        return False

    # ----------------------------------------------------
    # Test 6: Search Books
    # ----------------------------------------------------
    print("\nTest 6: Search Books (testuser1 searching for 'python')")
    res = requests.get(BASE_URL + 'books/?search=python', headers=headers1)
    if res.status_code == 200:
        books = res.json()
        if len(books) == 1 and books[0]['title'] == "Python Programming":
            print(f"[SUCCESS] Success: Search found exactly the correct book: '{books[0]['title']}'")
        else:
            print(f"[FAIL] Failed search. Returned: {books}")
            return False
    else:
        print(f"[FAIL] Failed searching books: {res.status_code}")
        return False

    # ----------------------------------------------------
    # Test 7: View Book Details
    # ----------------------------------------------------
    print("\nTest 7: View Book Details & Permission Isolation")
    # Test 7a: View own book
    res = requests.get(BASE_URL + f'books/{book1_id}/', headers=headers1)
    if res.status_code == 200:
        print("[SUCCESS] Success: testuser1 viewed their own book successfully.")
    else:
        print(f"[FAIL] Failed viewing own book: {res.status_code}")
        return False

    # Test 7b: View other's book (should be forbidden with 403)
    res = requests.get(BASE_URL + f'books/{book3_id}/', headers=headers1)
    if res.status_code == 403:
        print(f"[SUCCESS] Success: Access blocked with 403 Forbidden. Msg: {res.json().get('detail')}")
    else:
        print(f"[FAIL] Failed: Accessing other's book returned {res.status_code}, expected 403")
        return False

    # ----------------------------------------------------
    # Test 8: Update Book
    # ----------------------------------------------------
    print("\nTest 8: Update Book & Permission Isolation")
    # Test 8a: Update own book
    updated_data = {
        "title": "Django for Beginners (2nd Edition)",
        "author": "William S. Vincent",
        "description": "Updated Django book",
        "price": "45.00"
    }
    res = requests.put(BASE_URL + f'books/{book1_id}/', json=updated_data, headers=headers1)
    if res.status_code == 200:
        print(f"[SUCCESS] Success: Updated own book. New title: '{res.json().get('title')}'")
    else:
        print(f"[FAIL] Failed to update own book: {res.status_code} - {res.text}")
        return False

    # Test 8b: Update other's book (should be forbidden)
    res = requests.put(BASE_URL + f'books/{book3_id}/', json=updated_data, headers=headers1)
    if res.status_code == 403:
        print("[SUCCESS] Success: Blocked update on other user's book (403 Forbidden)")
    else:
        print(f"[FAIL] Failed: Updating other's book returned {res.status_code}, expected 403")
        return False

    # ----------------------------------------------------
    # Test 9: Refresh Token
    # ----------------------------------------------------
    print("\nTest 9: Refresh Token")
    refresh_data = {"refresh": refresh_token1}
    res = requests.post(BASE_URL + 'token/refresh/', json=refresh_data)
    if res.status_code == 200:
        new_access_token = res.json().get('access')
        if new_access_token:
            print("[SUCCESS] Success: Generated new access token successfully using refresh token.")
            # Verify new access token works
            test_headers = {"Authorization": f"Bearer {new_access_token}"}
            test_res = requests.get(BASE_URL + 'books/', headers=test_headers)
            if test_res.status_code == 200:
                print("[SUCCESS] Success: New access token verified working.")
            else:
                print("[FAIL] Failed: New access token not accepted")
                return False
        else:
            print("[FAIL] Failed: Access token absent in refresh response")
            return False
    else:
        print(f"[FAIL] Failed to refresh token: {res.status_code} - {res.text}")
        return False

    # ----------------------------------------------------
    # Test 10: Delete Book
    # ----------------------------------------------------
    print("\nTest 10: Delete Book & Permission Isolation")
    # Test 10a: Delete other's book (should be forbidden)
    res = requests.delete(BASE_URL + f'books/{book3_id}/', headers=headers1)
    if res.status_code == 403:
        print("[SUCCESS] Success: Blocked delete on other user's book (403 Forbidden)")
    else:
        print(f"[FAIL] Failed: Deleting other's book returned {res.status_code}, expected 403")
        return False

    # Test 10b: Delete own book
    res = requests.delete(BASE_URL + f'books/{book2_id}/', headers=headers1)
    if res.status_code == 204:
        print("[SUCCESS] Success: Deleted own book successfully (204 No Content)")
        # Verify it is deleted
        verify_res = requests.get(BASE_URL + f'books/{book2_id}/', headers=headers1)
        if verify_res.status_code == 404:
            print("[SUCCESS] Success: Book is no longer accessible (404 Not Found)")
        else:
            print(f"[FAIL] Failed: Book still returned status code {verify_res.status_code} after delete")
            return False
    else:
        print(f"[FAIL] Failed to delete own book: {res.status_code}")
        return False

    # ----------------------------------------------------
    # Test 11: Logout (Blacklisting Refresh Token)
    # ----------------------------------------------------
    print("\nTest 11: Logout (Blacklisting Refresh Token)")
    logout_data = {"refresh": refresh_token1}
    res = requests.post(BASE_URL + 'logout/', json=logout_data, headers=headers1)
    if res.status_code == 200:
        print("[SUCCESS] Success: Logged out and blacklisted refresh token.")
    else:
        print(f"[FAIL] Failed logout: {res.status_code} - {res.text}")
        return False

    # Test 11b: Try to refresh with blacklisted token (should fail)
    res = requests.post(BASE_URL + 'token/refresh/', json=refresh_data)
    if res.status_code in [400, 401]:
        print(f"[SUCCESS] Success: Blocked token refresh using blacklisted token (Status: {res.status_code})")
    else:
        print(f"[FAIL] Failed: Permitted token refresh using blacklisted token (Status: {res.status_code})")
        return False

    print("\n[COMPLETE] All 11 verification tests PASSED successfully!")
    return True

if __name__ == '__main__':
    run_tests()
