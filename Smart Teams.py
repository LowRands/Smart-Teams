import time

# Global variables for login system
usernames = {"Ethan", "Sami", "Daniel","Franklin", "Rio"}
passwords = {"Ethan": "pass1", "Sami": "pass2", "Daniel": "pass3", "Franklin": "pass4", "Rio": "pass5"}
valid_usernames = set() # Stores usernames that have successfully logged in

def login_attempt():
  """
  Handles a single login attempt.
  Returns True if login is successful, False otherwise.
  """
  print("\n=== Login ===")
  input_username = input("Enter username: ").strip()
  input_password = input("Enter password: ").strip()

  if input_username not in usernames: # Use global 'usernames'
    print("Invalid username.")
    time.sleep(1)
    return False
  else:
    if passwords.get(input_username) == input_password: # Use global 'passwords'
      print(f"Welcome, {input_username}!")
      valid_usernames.add(input_username) # Use global 'valid_usernames'
      time.sleep(1)
      return True
    else:
      print("Invalid login (username or password incorrect).")
      time.sleep(1)
      return False

def Verification():
  """
  Handles a single verification attempt.
  Returns True if verification is successful, False otherwise.
  """
  verify_answer = "21"
  print("\n=== Verification ===")
  print("To verify you're human, answer this question:")
  question = "What is 9 + 10? "
  user_answer = input(question)

  if user_answer.strip() == verify_answer:
    print("Verification successful. Access granted!")
    return True
  else:
    print("Verification failed. Access denied.")
    time.sleep(1)
    return False

# Main login and verification loop
successful_session = False
total_failed_attempts = 0
max_overall_attempts = 3 # Maximum attempts for the entire login+verification process
max_verification_retries = 2 # Number of retries allowed for verification *after* a successful login

while not successful_session and total_failed_attempts < max_overall_attempts:
  print(f"\nOverall Attempt {total_failed_attempts + 1} of {max_overall_attempts}")

  login_succeeded_this_attempt = login_attempt()

  if login_succeeded_this_attempt:
    verification_attempts_for_this_login = 0
    verification_passed_for_this_login = False

    while not verification_passed_for_this_login and verification_attempts_for_this_login <= max_verification_retries:
      print(f"  Verification retry {verification_attempts_for_this_login + 1} of {max_verification_retries + 1} for current login.")
      verification_succeeded_this_attempt = Verification()

      if verification_succeeded_this_attempt:
        successful_session = True
        verification_passed_for_this_login = True
        break # Exit inner verification loop
      else:
        verification_attempts_for_this_login += 1
        if verification_attempts_for_this_login <= max_verification_retries:
          print("Verification failed. Please try verification again for this login attempt.")
        else:
          print(f"Max verification retries ({max_verification_retries + 1}) exhausted for this successful login. Moving to next overall attempt.")
          # This full login-verification sequence counts as one failed overall attempt
          total_failed_attempts += 1
          break # Exit inner verification loop, proceed to next overall login attempt

  else: # Login failed
    print("Login failed. Please try again.")
    total_failed_attempts += 1

  if not successful_session and total_failed_attempts == max_overall_attempts:
    print("Alert sent to analyst: Max overall attempts reached.")

if successful_session:
  print("\nSuccessfully logged in and verified!")
else:
  print("\nAccess denied after multiple failed attempts.")