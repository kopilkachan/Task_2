import random
import string



def email_pass_name_random():
    def random_string():
            random_string = f'{random.randint(0, 10000)}{''.join(random.choices(string.ascii_letters, k=10))}'
            return random_string
    
    return {
        "email": f'{random_string()}@{random_string()}.{random_string()}'.lower(),
        "password": random_string(),
        "name": random_string()
    }
    