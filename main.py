from hashgestion import HashGestion
from aesgestion import AesGestion

print("\n\n\n----------------AES------------------\n")

monAes = AesGestion()

monAes.generate_aes_key()
monAes.save_aes_key_to_file("clefAes.key")
monAes.load_aes_key_from_file("clefAes.key")

