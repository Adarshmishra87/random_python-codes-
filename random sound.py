import pyttsx3
from faker import Faker
from faker.providers import internet

fake=Faker()
sound=pyttsx3.init()
for _ in range(10):
  sentencess=fake.sentences()
  sound.say(f"{sentencess}")
  sound.runAndWait()  