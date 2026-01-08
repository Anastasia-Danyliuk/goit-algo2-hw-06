import hashlib


class BloomFilter:
    def __init__(self, size=1000, num_hashes=3):
        self.size = size
        self.num_hashes = num_hashes
        self.bit_array = [0] * size

    def _get_hashes(self, item):
        indices = []
        for i in range(self.num_hashes):
            hash_string = f"{i}{item}".encode('utf-8')
            hash_value = int(hashlib.md5(hash_string).hexdigest(), 16)
            indices.append(hash_value % self.size)
        return indices

    def add(self, item):
        for idx in self._get_hashes(item):
            self.bit_array[idx] = 1

    def check(self, item):
        for idx in self._get_hashes(item):
            if self.bit_array[idx] == 0:
                return False
        return True


def check_password_uniqueness(bloom_filter, passwords):
    results = {}
    for pwd in passwords:
        if not isinstance(pwd, str) or pwd.strip() == "":
            results[str(pwd)] = "invalid value"
            continue

        if bloom_filter.check(pwd):
            results[pwd] = "already used"
        else:
            results[pwd] = "unique"
            bloom_filter.add(pwd)
    return results


if __name__ == "__main__":
    bloom = BloomFilter(size=1000, num_hashes=3)

    for p in ["password123", "admin123", "qwerty123"]:
        bloom.add(p)

    to_check = ["password123", "newpassword", "admin123", "guest"]
    final_results = check_password_uniqueness(bloom, to_check)

    for pwd, status in final_results.items():
        status_ua = "used" if status == "already used" else "unique"
        print(f"Password '{pwd}' — {status_ua}.")