
import os
import tempfile
import login_system as ls

# Use a temporary folder for test logs
original_directory = os.getcwd()

with tempfile.TemporaryDirectory() as test_directory:
    os.chdir(test_directory)

    fake_time = [1000.0]
    ls.now = lambda: fake_time[0]

    ls.users.clear()

    print("\nLOGIN ATTEMPT CONTROL - TEST RESULTS\n")

    # Test 1: Correct login
    ls.add_user("demo", "Practice-Only-Pass-1")
    result = ls.login("demo", "Practice-Only-Pass-1")
    assert result == "Login successful! Welcome."
    assert ls.users["demo"]["failed"] == 0
    print("Test 1 PASSED: Correct login")

    # Test 2: Two wrong attempts
    result1 = ls.login("demo", "wrong1")
    result2 = ls.login("demo", "wrong2")
    assert result1 == ls.SAME_MESSAGE
    assert result2 == ls.SAME_MESSAGE
    assert ls.users["demo"]["failed"] == 2
    print("Test 2 PASSED: Two wrong attempts")

    # Test 3: Successful login resets counter
    result = ls.login("demo", "Practice-Only-Pass-1")
    assert result == "Login successful! Welcome."
    assert ls.users["demo"]["failed"] == 0
    print("Test 3 PASSED: Counter reset")

    # Test 4: Three wrong attempts lock account
    ls.login("demo", "wrong1")
    ls.login("demo", "wrong2")
    result = ls.login("demo", "wrong3")
    assert "locked" in result.lower()
    assert ls.users["demo"]["locked_until"] == fake_time[0] + 300
    print("Test 4 PASSED: Account locked after three failures")

    # Test 5: Correct password during lock
    result = ls.login("demo", "Practice-Only-Pass-1")
    assert "locked" in result.lower()
    print("Test 5 PASSED: Correct password refused during lock")

    # Test 6: Move clock forward by 5 minutes and 1 second
    fake_time[0] += 301
    result = ls.login("demo", "Practice-Only-Pass-1")
    assert result == "Login successful! Welcome."
    print("Test 6 PASSED: Login works after lock expires")

    # Test 7: Unknown username gets same message
    wrong_password_result = ls.login("demo", "incorrect")
    unknown_result = ls.login("unknown-user-123", "anything")
    assert wrong_password_result == unknown_result
    print("Test 7 PASSED: Same error message")

    # Test 8: Passwords are stored only as salted hashes
    user = ls.users["demo"]
    assert set(user.keys()) == {
        "salt", "hash", "failed", "locked_until"
    }
    assert isinstance(user["salt"], bytes)
    assert isinstance(user["hash"], bytes)
    assert len(user["salt"]) == 16
    assert len(user["hash"]) == 32
    print("Test 8 PASSED: Salted password hash storage")

    # Test 9: Check login log
    with open("login_attempts.log", "r", encoding="utf-8") as file:
        logs = file.read()

    assert "SUCCESS" in logs
    assert "FAILURE" in logs
    assert "unknown-user" in logs
    assert "Practice-Only-Pass-1" not in logs
    assert "wrong1" not in logs
    print("Test 9 PASSED: Login logging without passwords")

    # Test 10: Lock one user, allow another
    ls.add_user("second_user", "Second-Practice-Pass-2")

    ls.login("demo", "bad1")
    ls.login("demo", "bad2")
    ls.login("demo", "bad3")

    assert "locked" in ls.login(
        "demo", "Practice-Only-Pass-1"
    ).lower()

    result = ls.login("second_user", "Second-Practice-Pass-2")
    assert result == "Login successful! Welcome."
    print("Test 10 PASSED: Other user can still log in")
    
    print("\nALL 10 TESTS PASSED SUCCESSFULLY!")

    os.chdir(original_directory)
