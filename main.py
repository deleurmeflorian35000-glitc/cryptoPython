from cryptoPV import AesGestion
from cryptoPV import HashGestion
from cryptoPV import RsaGestion

def main():
    hasher = HashGestion()
    text = "CIEL 2026!"
    digest = hasher.calculate_sha256(text)
    print(f"SHA256 (string) de \"{text}\": \n{digest}")

if __name__ == "__main__":
    main()
