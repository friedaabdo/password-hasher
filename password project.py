
# !pip install bcrypt
import bcrypt
import hashlib

#password list for reference:
#frieda - password - 5e884898da28047151d0e56f8dc6292773603d0d6aabbdd62a11ef721d1542d8
#zihao - saltsalt - 766edcd872bc061516ae2c8cd27773e4466e9961ccf7041db4e61118e86a657c
#ahmed - password - 5e884898da28047151d0e56f8dc6292773603d0d6aabbdd62a11ef721d1542d8
#meraz - hashhash - e71a1ead7a2f68c73c6177212d372181ade9df598cc7f47d5bc814bbe2af7324

user_database = [
  {'username_db': 'frieda', 'hashed_pw_db': '$2b$12$fSh.G4RuDj/900pa2Askh.q9TFhDns0N/p9btMcEkxznOhanrmY5G'},
  {'username_db': 'zihao', 'hashed_pw_db': '$2b$12$Vvkb4.bgPwHpkOrNmmMauOpJ1St3R0.agJEUs3cna/dvXFkYlGGX.'},
  {'username_db': 'ahmed', 'hashed_pw_db': '$2b$12$j.Fl9g2kvSiBzAk5F2uppebuItpT..hw72WC6xpmG5LhFvKZf.uU2'},
  {'username_db': 'meraz', 'hashed_pw_db': '$2b$12$g8rzcHZNjtWEQKsSP34J4.weHmv878JCnEcZb3Gzs/8vECF8lg9FC'}]

print("Welcome to the password hasher! Please input your username and password")

username_input:str
password_input:str

def user_inputs():
  un_input = input("Username: ")
  pw_input = input("Password: ")
  return [un_input, pw_input]

username_input, password_input = user_inputs()

print("this is the print in the user inputs block: ", username_input, password_input)

def existing_user(username_input):
  username_list = [d['username_db'] for d in user_database]
  for username in username_list:
    if username == username_input:
      print("Sorry, this username already exists. Please try another username.")
      username_input, password_input = user_inputs()
    else:
      createhashpw(password_input) #this will call hashpw if the first username in database doesn't match the input, will try to fix


def createhashpw(plaintextpw: str):
  pwbytes = plaintextpw.encode('utf-8') #Convert the pw to bytes (required for bcrypt)
  salt = bcrypt.gensalt() #Add salt
  hashed_password = bcrypt.hashpw(pwbytes, salt).decode('utf-8') #Decode the hash back to a string for storage
  return hashed_password


existing_user(username_input)

print(f"this is username: {username_input}, and this is password: {password_input}")

pw_hash_salt = createhashpw(password_input)

user_database.append({"username_db": username_input, "hashed_pw_db":pw_hash_salt}) #Add the user and hashed pw to the database

print("whats in the user db?? : ", user_database)

#SHA-256 demo for comparison purposes
def only_hash(password_input):

  #create a hash obj for SHA-256
  hash_object = hashlib.sha256()

  # Update the hash object with the data encoded to bytes (hashing requires bytes)
  hash_object.update(password_input.encode('utf-8'))

  # Get the hexadecimal representation of the hash
  hex_digest = hash_object.hexdigest()

  print(f"Original string: {password_input}")
  print(f"SHA-256 hash: {hex_digest}")
  return hex_digest

only_hash_pw = only_hash(password_input)

def password_check(stored_db):
    print("Would you like to check your password?")
    username_input, password_input = user_inputs()
    
    for user in user_database:
        if user['username_db'] != username_input:
            print("Sorry, the username or password are incorrect")
            user_inputs()
        elif user['username_db'] == username_input:
            password_input.encode("utf-8")
            user['hashed_pw_db'].encode("utf-8")
            if bcrypt.checkpw(password_input, user['hashed_pw_db']):
                print("Password verified successfully.")
            else:
                print("Sorry, the username or password are incorrect")

password_check(user_database)


