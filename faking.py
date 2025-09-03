from faker import Faker
from faker.providers import internet
fake=Faker()
for _ in range(5):
  print(f"Name:{fake.name()}, Address:{fake.address()}")

random_email=fake.email()
print(f"Random email:{random_email}")

random_sentences=fake.sentences()
print(f"Random sentences:{random_sentences}")


random_phonenumbers=fake.phone_number()

print(f"Random Numbers:{random_phonenumbers}")
