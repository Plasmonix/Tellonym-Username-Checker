import os
import asyncio
import random
import string

try:
    import aiohttp
except ModuleNotFoundError:
    os.system('pip install aiohttp')
    import aiohttp

class TellonymChecker:
    def __init__(self):
        self.available = 0
        self.unavailable = 0
        self.errors = 0

    def update_title(self):
        os.system(f"title Tellonym Checker - Available: {self.available} | Unavailable: {self.unavailable} | Errors: {self.errors}")

    def hit_saver(self, username: str):
        with open('hits.txt', 'a', encoding='utf8') as f:
            f.write(f'{username}\n')

    def generate_variants(self, username: str):
        """يعطي نسخ من الاسم بإضافة أرقام أو حروف صغيرة لجعل الاسم أكثر احتمالاً متاح"""
        variants = [username]
        for _ in range(2):  # إنشاء نسختين إضافيتين عشوائياً
            suffix = ''.join(random.choices(string.ascii_letters + string.digits, k=2))
            variants.append(f"{username}{suffix}")
        return variants

    async def check_username(self, client, username):
        try:
            async with client.get(f"https://tellonym.me/{username}",
                                  headers={'Host': 'tellonym.me',
                                           'Accept': 'text/html,application/xhtml+xml,application/xml;q=0.9,*/*;q=0.8',
                                           'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/102.0.5005.115 Safari/537.36',
                                           'Accept-Language': 'ar',
                                           'Connection': 'keep-alive'}) as res:
                if res.status == 404:
                    print(f"[\x1b[32mAVAILABLE\x1b[0m] {username}")
                    self.available += 1
                    self.hit_saver(username)
                else:
                    print(f"[\x1b[31mUNAVAILABLE\x1b[0m] {username}")
                    self.unavailable += 1
                self.update_title()
        except Exception as e:
            print(f"[\x1b[33mERROR\x1b[0m] {username} -> {e}")
            self.errors += 1
            self.update_title()

    async def checker(self, username_list):
        async with aiohttp.ClientSession() as client:
            tasks = []
            for name in username_list:
                for variant in self.generate_variants(name):
                    tasks.append(self.check_username(client, variant))
            await asyncio.gather(*tasks)

    def main(self):
        file_path = input('> Enter path to username list (e.g., user.txt): ')
        if not os.path.exists(file_path):
            print("File not found!")
            return
        with open(file_path, 'r', encoding='utf8') as f:
            usernames = [line.strip() for line in f if line.strip()]

        os.system("cls" if os.name == "nt" else "clear")
        asyncio.run(self.checker(usernames))

        print("\n✅ Finished!")
        print(f"Available: {self.available}")
        print(f"Unavailable: {self.unavailable}")
        print(f"Errors: {self.errors}")
        print("Available usernames saved in hits.txt")

if __name__ == "__main__":
    checker = TellonymChecker()
    checker.main()
