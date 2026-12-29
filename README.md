# CipherLab
#### Video Demo:  <https://youtu.be/njL7dp-CbiQ>
#### Description:
CipherLab is a cryptography toolkit that enables users to encrypt and decrypt messages using two different ciphering methods -- Caesar cipher and Affine cipher. It also allows the user to carry out brute-force attacks on encrypted messages without knowing the exact encryption keys.

My interest in Mathematics and cryptology inspired me to create this Python project, where I explored how mathematical concepts could be applied to programming. Through this project, I gained a better understanding of modular arithmetic, coprime integers and modular multiplicative inverses, as well as their applications in cryptography.

Caesar cipher is a substitution cipher that encrypts messages by shifting each alphabet a fixed number of positions. For instance, the message "hello", when shifted by a key of 3, produces "khoor". In my implementation, each letter is converted into its corresponding alphabetical index. Modular arithmetic is used to ensure that letters wrap around the alphabet when necessary. Decryption reverses this process by subtracting the key instead of adding it. Since there are only 26 possible keys, the programme can also perform a brute-force attack by attempting every possible key and displaying the corresponding decrypted messages.

Affine cipher builds on the foundation of Caesar cipher, where it encrypts messages using a linear math formula modulo the alphabet index. It requires two keys, a multiplication key, "a", and a shift key, "b". The encryption formula is                  E(x) = (ax +b) mod 26. The multiplication key "a", must be coprime to 26 to ensure that the encryption process is reversible, while "b" can be any integer from 0 to 25. As for decryption, the formula is D(x) = a^-1(y-b) mod 26, where it requires the modular multiplicative inverse of a. I implemented Python's built-in pow() function to calculate this inverse. There are 12 valid multiplication keys and 26 possible shift keys, resulting in 312 possible key combinations. The programme uses nested loops to attempt every combination during an Affine brute-force attack.

project.py -- This file contains the main programme and 6 custom functions:
main() -- provides an interactive menu, processes user inputs, handles invalid inputs and displays the results.
c_encrypt() -- encrypts a message using the Caesar cipher
c_decrypt() -- decrypts a Caesar-encrypted message
c_brute_force_attack() -- attempts all 26 Caesar keys
a_encrypt() -- encrypts a message using the Affine cipher
a_decrypt() -- decrypts an Affine-encrypted message
a_brute_force_attack() -- attempts all 312 Affine key combinations

test_project.py -- This file contains unit tests for the three Caesar cipher functions using pytest. These tests cover alphabetical wraparound, character preservation, invalid keys, encryption and decryption accuracy, and brute-force results.

While developing the CipherLab, I considered implementing either the Affine cipher or the Vigenère cipher alongside with the Caesar cipher. I ultimately chose the Affine cipher because it was more mathematically demanding and I was interested in exploring modular multiplicative inverses and the mathematical relationship between the two ciphers. I preserved capitalisation, spaces, punctuation and numbers so that the encrypted messages retain their original formatting. For the brute-force attacks, I chose dictionaries to associate each possible key with its corresponding decrypted message. Since the Affine cipher requires two keys, I used tuples as dictionary keys to represent each combination. I also separated the encryption and decryption functions from the main programme to make them independently testable. Invalid keys raise a ValueError within these functions, while exception handling in the main programme allows users to correct their inputs without restarting CipherLab.

To launch CipherLab, execute -- python project.py
Users can then select their preferred cipher and operation from the interactive menu. The programme continues running until the user selects the exit option.
To run the unit tests, execute -- pytest test_project.py
